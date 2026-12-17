# Sangam – Venue Recommendation Algorithm

## 1. Input Collection

The system collects:
- Number of participants (2–6).
- Each participant's approximate Pune area.
- Transport mode.
- Budget per person.
- Meetup date and time.
- Activity type.

## 2. Hard Filtering

Before ranking, the system removes venues that don't satisfy:
- Budget requirements.
- Activity category.
- Opening hours.
- Group size suitability.
- Maximum acceptable commute time.

## 3. Travel Time Estimation

The system estimates travel time from every participant's area to each eligible venue using routing data and transport-specific assumptions.

## 4. Fairness Calculation

**Spread:**

Spread = Maximum Travel Time − Median Travel Time

**Fairness Score:**

Score = 0.6 × (MaxTravel / 60) + 0.25 × (Spread / 60) + 0.15 × VenuePenalty

Where:
- MaxTravel = Longest participant commute in minutes.
- Spread = Difference between maximum and median commute.
- VenuePenalty = Normalized venue-quality penalty between 0 and 1.

## 5. Ranking

- Lower scores indicate better commute fairness and venue suitability.
- Sort eligible venues by ascending score.
- Return the top 3–5 recommendations.

## 6. Explanation

For every recommendation, display:
- Estimated travel time for each participant.
- Maximum commute time.
- Travel-time spread.
- Overall fairness score.
- Reasons why the venue was selected.

**Note:** This is the initial algorithm design. We'll test it using simulated groups before finalizing the ranking algorithm.