from flask_wtf import FlaskForm
from wtforms import BooleanField, SubmitField, SelectField
from wtforms.validators import (
    DataRequired,
)


class RadiologistRequestForm(FlaskForm):
    facility_id = SelectField(
        "Facility",
        coerce=int,
        validators=[DataRequired()],
    )

    submit = SubmitField("Request radiologist role")


class PreferencesForm(FlaskForm):
    dark_mode = BooleanField("Enable dark mode")
    submit = SubmitField("Save preferences")
