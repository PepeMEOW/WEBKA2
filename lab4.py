from flask import Blueprint, render_template, request, redirect, session
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from werkzeug.security import generate_password_hash, check_password_hash
from uuid import uuid4
lab4 = Blueprint('lab4', __name__)


@lab4.route('/lab4/')
def lab():
    return render_template('lab4/lab4.html')

@lab4.route('/lab4/div-form')
def div_form():
    return render_template('lab4/div-form.html')


@lab4.route('/lab4/div', methods=['POST'])
def div():
    x1 = request.form.get('x1', '').strip()
    x2 = request.form.get('x2', '').strip()

    if not x1 or not x2:
        return render_template(
            'lab4/result.html',
            title='Деление',
            error='Оба поля должны быть заполнены!'
        )

    try:
        x1 = int(x1)
        x2 = int(x2)
    except ValueError:
        return render_template(
            'lab4/result.html',
            title='Деление',
            error='Введите целые числа!'
        )

    if x2 == 0:
        return render_template(
            'lab4/result.html',
            title='Деление',
            error='На ноль делить нельзя!'
        )

    result = x1 / x2

    return render_template(
        'lab4/result.html',
        title='Деление',
        expr=f'{x1} / {x2} = {result}'
    )

@lab4.route('/lab4/sum-form')
def sum_form():
    return render_template('lab4/sum-form.html')


@lab4.route('/lab4/sum', methods=['POST'])
def sum_():
    x1 = request.form.get('x1')
    x2 = request.form.get('x2')
    x1 = int(x1) if x1 != '' else 0
    x2 = int(x2) if x2 != '' else 0
    return render_template('lab4/result.html', title='Сумма',
                           expr=f'{x1} + {x2} = {x1 + x2}')


@lab4.route('/lab4/mul-form')
def mul_form():
    return render_template('lab4/mul-form.html')


@lab4.route('/lab4/mul', methods=['POST'])
def mul():
    x1 = request.form.get('x1')
    x2 = request.form.get('x2')
    x1 = int(x1) if x1 != '' else 1
    x2 = int(x2) if x2 != '' else 1
    return render_template('lab4/result.html', title='Умножение',
                           expr=f'{x1} × {x2} = {x1 * x2}')


@lab4.route('/lab4/sub-form')
def sub_form():
    return render_template('lab4/sub-form.html')


@lab4.route('/lab4/sub', methods=['POST'])
def sub():
    x1 = request.form.get('x1')
    x2 = request.form.get('x2')
    if x1 == '' or x2 == '':
        return render_template('lab4/result.html', title='Вычитание',
                               error='Оба поля должны быть заполнены!')
    x1 = int(x1)
    x2 = int(x2)
    return render_template('lab4/result.html', title='Вычитание',
                           expr=f'{x1} − {x2} = {x1 - x2}')


@lab4.route('/lab4/pow-form')
def pow_form():
    return render_template('lab4/pow-form.html')


@lab4.route('/lab4/pow', methods=['POST'])
def pow_():
    x1 = request.form.get('x1')
    x2 = request.form.get('x2')
    if x1 == '' or x2 == '':
        return render_template('lab4/result.html', title='Степень',
                               error='Оба поля должны быть заполнены!')
    x1 = int(x1)
    x2 = int(x2)
    if x1 == 0 and x2 == 0:
        return render_template('lab4/result.html', title='Степень',
                               error='0 в степени 0 не определено!')
    return render_template('lab4/result.html', title='Степень',
                           expr=f'{x1} ^ {x2} = {x1 ** x2}')



tree_count = 0


@lab4.route('/lab4/tree', methods=['GET', 'POST'])
def tree():
    global tree_count

    if request.method == 'GET':
        return render_template('lab4/tree.html',
                               tree_count=tree_count)

    operation = request.form.get('operation')

    if operation == 'cut' and tree_count > 0:
        tree_count -= 1

    elif operation == 'plant' and tree_count < 10:
        tree_count += 1

    return redirect('/lab4/tree')




users = [
    {
        'id': '1',
        'login': 'alex',
        'password': generate_password_hash('123'),
        'name': 'Алексей Соловьев',
        'gender': 'Мужской'
    },
    {
        'id': '2',
        'login': 'boby',
        'password': generate_password_hash('555'),
        'name': 'Борис Бритва',
        'gender': 'Мужской'
    },
    {
        'id': '3',
        'login': 'Donald_Trump',
        'password': generate_password_hash('777'),
        'name': 'Дональд Трамп',
        'gender': 'Мужской'
    },
    {
        'id': '4',
        'login': 'LGGG',
        'password': generate_password_hash('999'),
        'name': 'Леди ГАГА',
        'gender': 'Женский'
    }
]


def get_current_user():
    user_id = session.get('user_id')

    for user in users:
        if user['id'] == user_id:
            return user

    return None


@lab4.route('/lab4/login', methods=['GET', 'POST'])
def login():
    user = get_current_user()

    if user:
        return render_template(
            'lab4/login.html',
            authorized=True,
            name=user['name']
        )

    login = ''
    error = ''

    if request.method == 'POST':
        login = request.form.get('login', '').strip()
        password = request.form.get('password', '')

        if not login:
            error = 'Не введён логин'

        elif not password.strip():
            error = 'Не введён пароль'

        else:
            for user in users:
                if (user['login'] == login and
                        check_password_hash(user['password'], password)):

                    session.pop('login', None)
                    session['user_id'] = user['id']
                    return redirect('/lab4/login')

            error = 'Неверные логин и/или пароль'

    return render_template(
        'lab4/login.html',
        authorized=False,
        login=login,
        error=error
    )


@lab4.route('/lab4/logout', methods=['POST'])
def logout():
    session.pop('user_id', None)
    session.pop('login', None)
    return redirect('/lab4/login')




@lab4.route('/lab4/weather', methods=['GET', 'POST'])
def weather():
    temperature = ''
    result = ''
    error = ''

    if request.method == 'POST':
        temperature = request.form.get('temperature', '').strip()

        if not temperature:
            error = 'Ошибка: не задана температура'

        else:
            try:
                temp = int(temperature)

                if temp < -30:
                    result = 'Слишком холодно'

                elif temp <= -17:
                    result = f'Очень холодно. Температура: {temp}°С'

                elif temp <= 0:
                    result = f'Холодно. Температура: {temp}°С'

                elif temp <= 15:
                    result = f'Прохладно. Температура: {temp}°С'

                elif temp <= 25:
                    result = f'Тепло. Температура: {temp}°С'

                elif temp <= 30:
                    result = f'Жарко. Температура: {temp}°С'

                else:
                    result = 'Слишком жарко'

            except ValueError:
                error = 'Введите целое число'

    return render_template(
        'lab4/weather.html',
        temperature=temperature,
        result=result,
        error=error
    )



@lab4.route('/lab4/concrete', methods=['GET', 'POST'])
def concrete():
    prices = {
        'М200': 4200,
        'М300': 4800,
        'М400': 5400,
        'М500': 6100
    }

    grade = 'М200'
    volume = ''
    error = ''
    total = None
    discount = 0

    if request.method == 'POST':
        grade = request.form.get('grade', '')
        volume = request.form.get('volume', '').strip()

        if grade not in prices:
            error = 'Выберите марку бетона'

        elif not volume:
            error = 'Не указан объём бетона'

        else:
            try:
                amount = Decimal(volume.replace(',', '.'))

                if not amount.is_finite():
                    error = 'Некорректный объём'

                elif amount <= 0:
                    error = 'Объём должен быть больше нуля'

                elif amount > 100:
                    error = 'Такого объёма сейчас нет в наличии'

                else:
                    total = prices[grade] * amount

                    if amount > 10:
                        discount = total * Decimal('0.10')
                        total -= discount

                    total = total.quantize(
                        Decimal('0.01'),
                        rounding=ROUND_HALF_UP
                    )

                    discount = Decimal(discount).quantize(
                        Decimal('0.01'),
                        rounding=ROUND_HALF_UP
                    )

            except InvalidOperation:
                error = 'Введите корректный объём'

    return render_template(
        'lab4/concrete.html',
        prices=prices,
        grade=grade,
        volume=volume,
        total=total,
        discount=discount,
        error=error
    )



@lab4.route('/lab4/register', methods=['GET', 'POST'])
def register():
    error = ''
    login = ''
    name = ''

    if request.method == 'POST':
        login = request.form.get('login', '').strip()
        name = request.form.get('name', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')

        if not login:
            error = 'Введите логин'

        elif not name:
            error = 'Введите имя'

        elif not password.strip():
            error = 'Введите пароль'

        elif password != confirm:
            error = 'Пароли не совпадают'

        elif any(user['login'] == login for user in users):
            error = 'Пользователь с таким логином уже существует'

        else:
            users.append({
                'id': str(uuid4()),
                'login': login,
                'name': name,
                'password': generate_password_hash(password),
                'gender': 'Не указан'
            })

            return redirect('/lab4/login')

    return render_template(
        'lab4/register.html',
        error=error,
        login=login,
        name=name
    )


@lab4.route('/lab4/users')
def users_list():
    current_user = get_current_user()

    if not current_user:
        return redirect('/lab4/login')

    public_users = [
        {
            'login': user['login'],
            'name': user['name']
        }
        for user in users
    ]

    return render_template(
        'lab4/users.html',
        users=public_users,
        current_login=current_user['login']
    )


@lab4.route('/lab4/edit', methods=['GET', 'POST'])
def edit_user():
    user = get_current_user()

    if not user:
        return redirect('/lab4/login')

    error = ''
    login = user['login']
    name = user['name']

    if request.method == 'POST':
        login = request.form.get('login', '').strip()
        name = request.form.get('name', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')

        if not login:
            error = 'Введите логин'

        elif not name:
            error = 'Введите имя'

        elif password != confirm:
            error = 'Пароли не совпадают'

        elif password and not password.strip():
            error = 'Пароль не может состоять только из пробелов'

        elif any(
            u['login'] == login and u['id'] != user['id']
            for u in users
        ):
            error = 'Этот логин уже занят'

        else:
            user['login'] = login
            user['name'] = name

            if password:
                user['password'] = generate_password_hash(password)

            return redirect('/lab4/users')

    return render_template(
        'lab4/edit.html',
        login=login,
        name=name,
        error=error
    )


@lab4.route('/lab4/delete', methods=['POST'])
def delete_user():
    user = get_current_user()

    if not user:
        return redirect('/lab4/login')

    users.remove(user)

    session.pop('user_id', None)
    session.pop('login', None)

    return redirect('/lab4/login')