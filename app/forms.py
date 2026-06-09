from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Email, Length, EqualTo

class RegistrationForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirmar', validators=[DataRequired(), EqualTo('password')])

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired()])

class ContactForm(FlaskForm):
    subject = StringField('Asunto', validators=[DataRequired(), Length(max=200)])
    body = TextAreaField('Mensaje', validators=[DataRequired(), Length(min=5)])

class SearchForm(FlaskForm):
    q = StringField('q', validators=[DataRequired(), Length(min=1)])
