from flask import current_app as app, render_template, redirect, url_for, request, flash, session, jsonify
from .models import User, Message, ChatMessage
from .forms import RegistrationForm, LoginForm, ContactForm, SearchForm
from . import db
from werkzeug.security import generate_password_hash, check_password_hash


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash('Email ya registrado', 'warning')
            return redirect(url_for('register'))
        u = User(username=form.username.data, email=form.email.data,
                 password=generate_password_hash(form.password.data))
        db.session.add(u)
        db.session.commit()
        flash('Registrado. Espera aprobación del administrador.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            if not user.approved:
                flash('Cuenta pendiente de aprobación humana.', 'warning')
                return redirect(url_for('login'))
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Bienvenido', 'success')
            return redirect(url_for('index'))
        flash('Credenciales inválidas', 'danger')
    return render_template('login.html', form=form)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        if 'user_id' in session:
            msg = Message(subject=form.subject.data, body=form.body.data, user_id=session['user_id'])
            db.session.add(msg)
            db.session.commit()
            flash('Mensaje enviado a tu buzón.', 'success')
            return redirect(url_for('contact'))
        else:
            flash('Debes iniciar sesión para enviar al buzón.', 'warning')
    return render_template('contact.html', form=form)


@app.route('/mailbox')
def mailbox():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    msgs = Message.query.filter_by(user_id=session['user_id']).order_by(Message.created_at.desc()).all()
    return render_template('mailbox.html', messages=msgs)


@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        username = request.form.get('username', 'anon')[:80]
        text = request.form.get('text', '')[:1000]
        if text:
            cm = ChatMessage(username=username, text=text)
            db.session.add(cm)
            db.session.commit()
            return redirect(url_for('chat'))
    msgs = ChatMessage.query.order_by(ChatMessage.created_at.desc()).limit(50).all()
    return render_template('chat.html', messages=msgs)


@app.route('/search', methods=['GET', 'POST'])
def search():
    form = SearchForm()
    results = []
    if form.validate_on_submit():
        q = form.q.data
        results = User.query.filter(User.username.contains(q)).all()
    return render_template('search.html', form=form, results=results)


@app.route('/sitemap')
def sitemap_page():
    sections = {
        'principales': ['Inicio', 'Registro', 'Iniciar sesión', 'Ayuda', 'Contáctanos'],
        'secundarias': ['Buzón', 'Chat', 'Recuperar contraseña', 'Mapa del sitio'],
        'adicionales': ['Buscar', 'Soporte']
    }
    return render_template('sitemap.html', sections=sections)


@app.route('/sitemap.xml')
def sitemap_xml():
    pages = [url_for('index', _external=True), url_for('register', _external=True), url_for('login', _external=True)]
    xml = render_template('sitemap.xml', pages=pages)
    return app.response_class(xml, mimetype='application/xml')


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    # very simple admin check
    uid = session.get('user_id')
    if not uid:
        return redirect(url_for('login'))
    user = User.query.get(uid)
    if not user or not user.is_admin:
        flash('Acceso denegado', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        action = request.form.get('action')
        target = int(request.form.get('target'))
        tuser = User.query.get(target)
        if tuser:
            if action == 'approve':
                tuser.approved = True
            elif action == 'reject':
                db.session.delete(tuser)
        db.session.commit()

    pending = User.query.filter_by(approved=False).all()
    return render_template('admin.html', pending=pending)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404
