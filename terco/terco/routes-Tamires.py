from flask import render_template, Blueprint

bp = Blueprint('main', __name__)

@bp.route('/')
def home():
    return render_template('home.html')

@bp.route('/oracoes')
def oracoes():
    return render_template('oracoes.html')

@bp.route('/terco')
def terco():
    return render_template('terco.html')

