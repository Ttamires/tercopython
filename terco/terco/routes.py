from flask import render_template, Blueprint

bp = Blueprint('main', __name__)

@bp.route('/')
def home():
    return render_template('home.html')


@bp.route('/oracoes')    # CORRETO
def oracoes():
    return render_template('oracoes.html')

@bp.route('/terco')     # CORRETO
def terco():
    return render_template('terco.html')

@bp.route('/novena')     # CORRETO
def novena():
    return render_template('novena.html')