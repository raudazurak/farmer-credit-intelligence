import streamlit as st

# ---------------------------------------------------------
# PAGE SETUP
# ---------------------------------------------------------

st.set_page_config(
    page_title="Inclusive Farmer Credit Assessment",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 Inclusive Farmer Credit Assessment")
st.caption("Evidence-based decision support prototype")

st.info(
    "This tool assesses the strength of available farmer evidence. "
    "It does not predict the probability of loan repayment."
)


# ---------------------------------------------------------
# APPLICATION DETAILS
# ---------------------------------------------------------

st.subheader("Application Details")

col1, col2 = st.columns(2)

with col1:
    farmer_id = st.text_input("Farmer ID")
    region = st.text_input("Region / Operational Area")
    crop = st.text_input("Main Crop")

with col2:
    loan_amount = st.number_input(
        "Requested Loan Amount (GHS)",
        min_value=0.0,
        step=100.0
    )

    farming_years = st.number_input(
        "Years of Farming Experience",
        min_value=0,
        step=1
    )

    first_time_borrower = st.selectbox(
        "First-time borrower?",
        ["Yes", "No"]
    )


st.divider()


# ---------------------------------------------------------
# PART A — GROUP-LENDING READINESS
# ---------------------------------------------------------

st.header("Part A — Group-Lending Readiness")

st.caption(
    "These are operational requirements. "
    "They do not contribute points to the evidence-strength score."
)

within_area = st.checkbox(
    "Farmer is within the lender's operational area"
)

can_join_group = st.checkbox(
    "Farmer can participate in a loan group"
)

group_formed = st.checkbox(
    "Required loan group has been formed"
)

group_size_ok = st.checkbox(
    "Group size meets the lender's policy"
)

mutual_guarantee = st.checkbox(
    "Mutual guarantee arrangement is understood"
)

contribution_available = st.checkbox(
    "Required farmer contribution is available, where applicable"
)


# Count completed readiness checks
group_checks = [
    within_area,
    can_join_group,
    group_formed,
    group_size_ok,
    mutual_guarantee,
    contribution_available
]

completed_checks = sum(group_checks)
total_checks = len(group_checks)

st.write(f"**Group readiness: {completed_checks} of {total_checks} requirements completed**")


# Simple readiness interpretation
if completed_checks == total_checks:
    st.success("Group readiness status: Ready")
else:
    st.warning(
        "Group readiness status: Action required before disbursement."
    )

if not group_formed:
    st.caption(
        "Not already belonging to a group does not count against the farmer. "
        "An eligible farmer may join or form a group where required."
    )


st.divider()


# ---------------------------------------------------------
# PART B — INDIVIDUAL FARMER EVIDENCE SCORE
# ---------------------------------------------------------

st.header("Part B — Farmer Evidence Assessment")

st.caption(
    "Score each feature according to the strength of evidence available."
)

st.markdown(
    """
**Evidence levels**

- **0** — Missing, unclear or seriously inconsistent
- **1** — Available but mainly self-reported or partly verified
- **2** — Supported by independent or verifiable evidence
"""
)


# ---------------------------------------------------------
# SCORE OPTIONS
# ---------------------------------------------------------

score_options = {
    "0 — Missing / unclear": 0,
    "1 — Self-reported / partly verified": 1,
    "2 — Independently verified": 2
}


# ---------------------------------------------------------
# EVIDENCE FEATURES
# ---------------------------------------------------------

farm_score_label = st.selectbox(
    "Farm existence & acreage",
    list(score_options.keys()),
    key="farm"
)

cost_score_label = st.selectbox(
    "Crop-specific production cost",
    list(score_options.keys()),
    key="cost"
)

yield_score_label = st.selectbox(
    "Expected yield",
    list(score_options.keys()),
    key="yield"
)

market_score_label = st.selectbox(
    "Market / selling-price evidence",
    list(score_options.keys()),
    key="market"
)

timing_score_label = st.selectbox(
    "Credit timing",
    list(score_options.keys()),
    key="timing"
)

history_score_label = st.selectbox(
    "Farming history",
    list(score_options.keys()),
    key="history"
)

cashflow_score_label = st.selectbox(
    "Seasonal cash-flow picture",
    list(score_options.keys()),
    key="cashflow"
)


# ---------------------------------------------------------
# REPAYMENT HISTORY — SPECIAL N/A RULE
# ---------------------------------------------------------

repayment_options = {
    "0 — Verified negative history": 0,
    "1 — Positive history, weakly documented": 1,
    "2 — Verified positive repayment / savings history": 2,
    "N/A — No previous borrowing history": None
}

repayment_label = st.selectbox(
    "Previous repayment / savings behaviour",
    list(repayment_options.keys()),
    key="repayment"
)


# ---------------------------------------------------------
# CONVERT SELECTIONS INTO NUMBERS
# ---------------------------------------------------------

scores = [
    score_options[farm_score_label],
    score_options[cost_score_label],
    score_options[yield_score_label],
    score_options[market_score_label],
    score_options[timing_score_label],
    score_options[history_score_label],
    score_options[cashflow_score_label]
]

repayment_score = repayment_options[repayment_label]

if repayment_score is not None:
    scores.append(repayment_score)


# ---------------------------------------------------------
# CALCULATE EVIDENCE STRENGTH
# ---------------------------------------------------------

points_earned = sum(scores)
maximum_points = len(scores) * 2

if maximum_points > 0:
    evidence_strength = (points_earned / maximum_points) * 100
else:
    evidence_strength = 0


st.divider()


# ---------------------------------------------------------
# RESULTS
# ---------------------------------------------------------

st.subheader("Evidence Strength")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="Evidence Strength",
        value=f"{evidence_strength:.1f}%"
    )

with col2:
    st.metric(
        label="Applicable Points",
        value=f"{points_earned} / {maximum_points}"
    )


st.progress(evidence_strength / 100)


# ---------------------------------------------------------
# SIMPLE INTERPRETATION
# ---------------------------------------------------------

if evidence_strength >= 75:
    st.success("Evidence level: Strong")
elif evidence_strength >= 50:
    st.warning("Evidence level: Moderate")
else:
    st.error("Evidence level: Limited")


st.info(
    f"The applicant demonstrated {evidence_strength:.1f}% of the "
    "maximum available evidence that could be assessed."
)

st.error(
    "Important: This percentage is NOT the farmer's probability of repayment."
)


# ---------------------------------------------------------
# INCLUSION NOTE
# ---------------------------------------------------------

st.divider()

st.caption(
    "Inclusive assessment safeguard: Gender, tribe, religion, disability, "
    "marital status and age alone are not used to calculate this score."
)