
import streamlit as st


WEIGHTS = {
    "D": 1.0,
    "A": 1.0,
    "V": 1.0,
    "T": 1.0,
    "P": 5.0,
    "C_L": 5.0,
    "G": 10.0
}


COMPONENTS = {
    "D": {
        "name": "Distance to Goal",
        "description": (
            "How far is the shooter from the goal? "
            "A player closer to the goal gets a higher score "
            "because it is usually easier to score from nearby."
        ),
        "formula": "Closer to the goal = higher score",
        "unit": "m"
    },
    "A": {
        "name": "Shot Angle",
        "description": (
            "How directly can the player shoot at the goal? "
            "A player facing the goal has a better shooting angle "
            "than a player shooting from the side."
        ),
        "formula": "A more direct shot = higher score",
        "unit": "°"
    },
    "V": {
        "name": "Shot Speed",
        "description": (
            "How fast does the puck travel towards the goal? "
            "A faster shot gets a higher score."
        ),
        "formula": "Faster shot = higher score",
        "unit": "km/h"
    },
    "T": {
        "name": "Time to Shot",
        "description": (
            "How much time passed between the team entering "
            "the attacking zone and taking the shot? "
            "A quicker attack gets a higher score."
        ),
        "formula": "Less time = higher score",
        "unit": "s"
    },
    "P": {
        "name": "Defensive Pressure",
        "description": (
            "How close are the opposing players to the shooter? "
            "The closer the defenders are, the more pressure "
            "the shooter is under."
        ),
        "formula": "Based on the distance to opposing players",
        "unit": ""
    },
    "C_L": {
        "name": "Defenders in the Shooting Lane",
        "description": (
            "Are opposing players standing between the shooter "
            "and the goal? Defenders in the way can make it harder "
            "for the puck to reach the goal."
        ),
        "formula": "Based on defenders between the shooter and the goal",
        "unit": ""
    },
    "G": {
        "name": "Goalie Positioning",
        "description": (
            "How well is the goalie positioned to stop the shot? "
            "A goalie covering more of the goal makes it harder "
            "for the shooter to score."
        ),
        "formula": "Based on the goalie's position relative to the puck and goal",
        "unit": ""
    }
}


def format_value(value, unit=""):
    if value is None:
        return "N/A"

    try:
        value = float(value)

        if value != value:
            return "N/A"

        if unit == "m":
            return f"{value:.2f} m"

        if unit == "°":
            return f"{value:.2f}°"

        if unit == "km/h":
            return f"{value:.1f} km/h"

        if unit == "s":
            return f"{value:.2f} s"

        return f"{value:.2f}"

    except (ValueError, TypeError):
        return "N/A"


@st.dialog("Understanding the AttackScore", width="large")
def show_attack_score_info(attack_score, component_values):

    st.markdown(
        """
        The **AttackScore** helps you understand how dangerous
        a hockey situation is.

        It looks at seven different things, such as the shooter's
        position, the defenders and the goalie.

        Each factor contributes to the final score.
        """
    )

    st.divider()

    if attack_score is not None:
        st.metric(
            "Current AttackScore",
            f"{attack_score:.2f} / 100"
        )
    else:
        st.metric("Current AttackScore", "N/A")

    st.markdown("### The seven components")

    for key, component in COMPONENTS.items():
        value = component_values.get(key)
        weight = WEIGHTS[key]

        with st.container(border=True):
            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"**{component['name']} ({key})**")

            with col2:
                st.metric(
                    "Current value",
                    format_value(value, component["unit"])
                )

            st.write(component["description"])

            st.caption(
                f"What matters: {component['formula']}"
            )

            st.caption(
                f"Importance in the AttackScore: {weight:.0f}"
            )

    st.divider()

    st.markdown("### How is the final score calculated?")

    st.write(
        "All seven factors are combined to calculate the final "
        "AttackScore. Some factors have a bigger influence than others."
    )

    st.latex(
        r"""
        AttackScore =
        \frac{
        D + A + V + T + 5P + 5C_L + 10G
        }{24}
        """
    )

    st.write(
        "The goalie's position has the biggest influence on the score. "
        "Defensive pressure and defenders in the shooting lane are also "
        "especially important. The other four factors have a smaller "
        "influence."
    )

    st.caption(
        "A higher AttackScore means a more promising attacking situation. "
        "The score is an estimate, not a guarantee that a goal will be scored."
    )

    st.caption(
        "If some information is missing, certain values may show N/A. "
        "Situations behind the goal are handled separately."
    )
