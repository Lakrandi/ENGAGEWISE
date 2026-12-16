import os
import pandas as pd


CATEGORY_MAP = {
    "resource": "content_clicks",
    "oucontent": "content_clicks",
    "subpage": "content_clicks",
    "url": "content_clicks",
    "page": "content_clicks",
    "glossary": "content_clicks",
    "ouwiki": "content_clicks",
    "forumng": "forum_clicks",
    "oucollaborate": "collab_clicks",
    "ouelluminate": "collab_clicks",
    "externalquiz": "quiz_clicks",
    "quiz": "quiz_clicks",
    "homepage": "homepage_clicks",
}


def load_oulad_slice(raw_dir: str, code_module: str, code_presentation: str):
    student_info = pd.read_csv(os.path.join(raw_dir, "studentInfo.csv"))
    reg = pd.read_csv(os.path.join(raw_dir, "studentRegistration.csv"))
    vle = pd.read_csv(os.path.join(raw_dir, "vle.csv"))
    assessments = pd.read_csv(os.path.join(raw_dir, "assessments.csv"))
    student_assess = pd.read_csv(os.path.join(raw_dir, "studentAssessment.csv"))

    students = (
        student_info[
            (student_info["code_module"] == code_module)
            & (student_info["code_presentation"] == code_presentation)
        ]
        .merge(reg, on=["code_module", "code_presentation", "id_student"], how="left")
        .drop_duplicates(subset=["code_module", "code_presentation", "id_student"])
        .copy()
    )

    slice_vle = vle[
        (vle["code_module"] == code_module) & (vle["code_presentation"] == code_presentation)
    ].copy()

    click_chunks = []
    for chunk in pd.read_csv(os.path.join(raw_dir, "studentVle.csv"), chunksize=500_000):
        filtered = chunk[
            (chunk["code_module"] == code_module)
            & (chunk["code_presentation"] == code_presentation)
        ]
        if not filtered.empty:
            click_chunks.append(filtered)

    clicks = pd.concat(click_chunks, ignore_index=True) if click_chunks else pd.DataFrame(
        columns=["code_module", "code_presentation", "id_student", "id_site", "date", "sum_click"]
    )
    clicks = clicks.drop_duplicates().copy()
    clicks = clicks.merge(slice_vle[["id_site", "activity_type"]], on="id_site", how="left")

    slice_assess = assessments[
        (assessments["code_module"] == code_module)
        & (assessments["code_presentation"] == code_presentation)
    ].copy()
    submissions = student_assess.merge(
        slice_assess[["id_assessment", "assessment_type", "date", "weight"]],
        on="id_assessment",
        how="inner",
    )

    return students, clicks, submissions


def build_cutoff_table(
    students: pd.DataFrame,
    clicks: pd.DataFrame,
    submissions: pd.DataFrame,
    cutoff_week: int,
) -> pd.DataFrame:
    cutoff_day = cutoff_week * 7
    df = students.copy()

    df["is_withdrawn"] = (df["final_result"] == "Withdrawn").astype(int)
    df["unregistered_by_cutoff"] = (
        df["date_unregistration"].notnull() & (df["date_unregistration"] <= cutoff_day)
    ).astype(int)

    # Filter clicks up to cutoff_day
    c_sub = clicks[clicks["date"] <= cutoff_day].copy()
    c_sub["week"] = c_sub["date"].apply(lambda d: 0 if d < 0 else (d // 7) + 1)

    pos_clicks = c_sub[c_sub["week"] >= 1]
    week_cols = [f"clicks_w{w}" for w in range(1, cutoff_week + 1)]

    if not pos_clicks.empty:
        weekly = (
            pos_clicks.groupby(["id_student", "week"])["sum_click"]
            .sum()
            .unstack(fill_value=0)
        )
        for w in range(1, cutoff_week + 1):
            col_name = f"clicks_w{w}"
            df[col_name] = df["id_student"].map(weekly[w] if w in weekly.columns else pd.Series(dtype=float))

        # Category click totals up to cutoff_day
        pos_clicks = pos_clicks.copy()
        pos_clicks["cat"] = pos_clicks["activity_type"].map(CATEGORY_MAP).fillna("other_clicks")
        cat_pivot = (
            pos_clicks.groupby(["id_student", "cat"])["sum_click"]
            .sum()
            .unstack(fill_value=0)
        )
        for cat_col in sorted(set(CATEGORY_MAP.values()) | {"other_clicks"}):
            out_col = f"{cat_col}_w{cutoff_week}"
            df[out_col] = df["id_student"].map(
                cat_pivot[cat_col] if cat_col in cat_pivot.columns else pd.Series(dtype=float)
            )
    else:
        for col_name in week_cols:
            df[col_name] = float("nan")

    existing_w_cols = [c for c in week_cols if c in df.columns]
    df[f"active_weeks_w1_w{cutoff_week}"] = (df[existing_w_cols] > 0).sum(axis=1)
    df[f"total_clicks_w1_w{cutoff_week}"] = df[existing_w_cols].sum(axis=1, min_count=1)
    df[f"click_diff_w{cutoff_week}_minus_w1"] = df[f"clicks_w{cutoff_week}"] - df["clicks_w1"]

    # Assessment submissions on or before cutoff_day
    s_sub = submissions[submissions["date_submitted"] <= cutoff_day]
    if not s_sub.empty:
        assess_agg = (
            s_sub.groupby("id_student")
            .agg(
                **{
                    f"assess_count_w{cutoff_week}": ("id_assessment", "count"),
                    f"avg_score_w{cutoff_week}": ("score", "mean"),
                }
            )
            .reset_index()
        )
        df = df.merge(assess_agg, on="id_student", how="left")
    else:
        df[f"assess_count_w{cutoff_week}"] = 0
        df[f"avg_score_w{cutoff_week}"] = float("nan")

    df[f"assess_count_w{cutoff_week}"] = df[f"assess_count_w{cutoff_week}"].fillna(0).astype(int)

    # Evidence readiness status
    active_col = f"active_weeks_w1_w{cutoff_week}"
    total_col = f"total_clicks_w1_w{cutoff_week}"

    def _evidence_status(row):
        if pd.isna(row[total_col]) or row[active_col] == 0:
            return "Insufficient"
        if row[active_col] <= 2:
            return "Limited"
        return "Sufficient"

    df[f"evidence_status_w{cutoff_week}"] = df.apply(_evidence_status, axis=1)
    return df


def main():
    raw_dir = "raw"
    out_dir = "Processed" if os.path.exists("Processed") else "processed"
    os.makedirs(out_dir, exist_ok=True)

    slices_and_cutoffs = [
        ("DDD", "2014J", 4),
        ("DDD", "2014J", 6),
        ("DDD", "2014J", 8),
        ("BBB", "2013B", 4),
        ("BBB", "2013B", 6),
        ("BBB", "2013B", 8),
        ("FFF", "2013B", 4),
        ("FFF", "2013B", 6),
        ("FFF", "2013B", 8),
    ]

    cache = {}
    for mod, pres, week in slices_and_cutoffs:
        key = (mod, pres)
        if key not in cache:
            cache[key] = load_oulad_slice(raw_dir, mod, pres)
        students, clicks, submissions = cache[key]
        out_df = build_cutoff_table(students, clicks, submissions, week)
        filename = f"{mod.lower()}_{pres.lower()}_w{week}_clean.csv"
        out_path = os.path.join(out_dir, filename)
        out_df.to_csv(out_path, index=False)
        print(f"Saved {out_path} -> shape {out_df.shape}")


if __name__ == "__main__":
    main()