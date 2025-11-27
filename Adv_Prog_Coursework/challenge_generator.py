import json
import random

import numpy as np
import pandas as pd


def create_challenge(df, *, seed=None, min_z_score=1.3, max_attempts=100):
    """Pick a sample from the dataset and flag a single subtle outlier."""

    rng = random.Random(seed)

    for attempt in range(1, max_attempts + 1):
        sample_size = rng.randint(14, 15)
        sample_seed = rng.randrange(10**9) if seed is not None else None
        batch = df.sample(n=sample_size, random_state=sample_seed).copy().reset_index(drop=True)
        batch["z_score"] = 0.0

        groups_with_variance = 0
        for study_time, group in batch.groupby("studytime"):
            if len(group) < 3:
                continue
            spread = group["G3"].std()
            if spread == 0 or np.isnan(spread):
                continue
            mean_grade = group["G3"].mean()
            batch.loc[group.index, "z_score"] = ((group["G3"] - mean_grade) / spread).abs()
            groups_with_variance += 1

        if groups_with_variance < 3:
            continue

        lead_score = batch["z_score"].max()
        if lead_score < min_z_score:
            continue

        winner_idx = batch["z_score"].idxmax()
        runner_up = batch.drop(index=winner_idx)["z_score"].max()
        gap = lead_score - (runner_up or 0)

        winner = batch.loc[winner_idx]
        if not (1 < winner["G3"] < 19):
            continue
        if gap < 0.15:
            continue

        chosen_batch = batch
        break
    else:
        raise ValueError(
            "Spent all attempts without finding a clean outlier. "
            "Try loosening the settings or pick another seed."
        )

    shuffled_ids = [f"S{i + 1}" for i in range(len(chosen_batch))]
    rng.shuffle(shuffled_ids)

    students = []
    outlier_id = None
    outlier_info = None
    for new_id, (_, row) in zip(shuffled_ids, chosen_batch.iterrows()):
        student_record = {
            "id": new_id,
            "studytime": int(row["studytime"]),
            "G3": int(row["G3"]),
        }
        students.append(student_record)
        if row.name == winner_idx:
            outlier_id = new_id
            outlier_info = {
                "id": new_id,
                "studytime": student_record["studytime"],
                "G3": student_record["G3"],
                "z_score": round(float(row["z_score"]), 2),
            }

    students.sort(key=lambda item: item["id"])
    return students, outlier_id, outlier_info

def main():
    df = pd.read_csv("data/student-mat.csv", sep=";")[ ["studytime", "G3"] ].dropna()
    df["studytime"] = df["studytime"].astype(int)
    df["G3"] = df["G3"].astype(int)

    try:
        result = create_challenge(df, seed=None, min_z_score=1.3)
    except ValueError as err:
        print(f"[warn] {err} — giving it another shot with a softer threshold")
        result = create_challenge(df, seed=None, min_z_score=1.1)

    students, outlier_id, outlier_info = result
    overall_corr = df["studytime"].corr(df["G3"])

    peer_scores = [s["G3"] for s in students if s["studytime"] == outlier_info["studytime"]]
    if not peer_scores:
        raise ValueError("Sampled list ended up without the outlier's peer group")
    peer_mean = sum(peer_scores) / len(peer_scores)
    offset = outlier_info["G3"] - peer_mean

    if offset < 0:
        explanation = (
            f"{outlier_id} studies {outlier_info['studytime']} hours but only scores {outlier_info['G3']}. "
            f"That's roughly {abs(offset):.1f} points below the peers who average {peer_mean:.1f}."
        )
    else:
        explanation = (
            f"{outlier_id} studies {outlier_info['studytime']} hours yet reaches {outlier_info['G3']} points, "
            f"about {offset:.1f} above the group mean of {peer_mean:.1f}."
        )

    challenge = {
        "title": "The Rogue Student",
        "description": "Analyze the student performance data below. One student's result doesn't fit the statistical pattern. Identify the outlier.",
        "question": "Which student has an unusual grade compared to their study time?",
        "hint": "Identify the student whose grade deviates the most from others in the same study-time category.",
        "students": students,
        "answer_id": outlier_id,
        "explanation": explanation,
        "stats": {
            "total_students": len(students),
            "correlation": round(overall_corr, 3),
            "outlier_z_score": outlier_info["z_score"],
        },
    }

    with open("challenge.json", "w", encoding="utf-8") as handle:
        json.dump(challenge, handle, indent=2, ensure_ascii=False)

    print(
        f"[ok] challenge.json ready with {len(students)} students — outlier {outlier_id} "
        f"(study={outlier_info['studytime']}, grade={outlier_info['G3']}, z={outlier_info['z_score']})"
    )


if __name__ == "__main__":
    main()