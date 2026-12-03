from flask import Blueprint, render_template, request, make_response, redirect
lab3 = Blueprint('lab3', __name__)


@lab3.route('/lab3/')
def lab():
    name = request.cookies.get('name') or 'аноним'
    age = request.cookies.get('age') or 'неизвестен'
    name_color = request.cookies.get('name_color') or 'black'
    return render_template('lab3/lab3.html', name=name, age=age, name_color=name_color)



@lab3.route('/lab3/cookie')
def cookie():
    resp = make_response(redirect('/lab3/'))
    resp.set_cookie('name', 'Leha', max_age=5)
    resp.set_cookie('age', '20')
    resp.set_cookie('name_color', 'pink')
    return resp

@lab3.route('/lab3/del_cookie')
def del_cookie():
    resp = make_response(redirect('/lab3'))
    resp.delete_cookie('name')
    resp.delete_cookie('age')
    resp.delete_cookie('name_color')
    return resp

@lab3.route('/lab3/form1')
def form1():
    errors = {}

    user = request.args.get('user')
    if user == '':
        errors['user'] = 'Заполните поле!'

    age = request.args.get('age')
    if age == '':
        errors['age'] = 'Заполните поле!'

    sex = request.args.get('sex')

    return render_template('lab3/form1.html', user=user, age=age, sex=sex, errors=errors)



@lab3.route('/lab3/order')
def order():
    return render_template('lab3/order.html')


@lab3.route('/lab3/pay')
def pay():
    price = 0
    drink = request.args.get('drink')
    # Пусть кофе стоит 120 рублей, чёрный чай - 80 рублей, зелёный - 70 рублей.
    if drink == 'cofee':
        price = 120
    elif drink == 'black-tea':
        price = 80
    else:
        price = 70

    # Добавка молока удорожает напиток на 30 рублей, а сахара - на 10.
    if request.args.get('milk') == 'on':
        price += 30
    if request.args.get('sugar') == 'on':
        price += 10

    return render_template('lab3/pay.html', price=price)

@lab3.route('/lab3/success')
def success():
    price = request.args.get('price')
    return render_template('lab3/success.html', price=price)

@lab3.route('/lab3/settings')
def settings():
    color = request.args.get('color')
    bg_color = request.args.get('bg_color')
    font_size = request.args.get('font_size')
    font_style = request.args.get('font_style')

    if color or bg_color or font_size or font_style:
        resp = make_response(redirect('/lab3/settings'))
        if color:
            resp.set_cookie('color', color)
        if bg_color:
            resp.set_cookie('bg_color', bg_color)
        if font_size:
            resp.set_cookie('font_size', font_size)
        if font_style:
            resp.set_cookie('font_style', font_style)
        return resp

    color = request.cookies.get('color')
    bg_color = request.cookies.get('bg_color')

    font_size = request.cookies.get('font_size')
    font_style = request.cookies.get('font_style')
    resp = make_response(render_template('lab3/settings.html',
    color=color,
    bg_color=bg_color,
    font_size=font_size,
    font_style=font_style))

    return resp






shelves = {
    'lower': 'нижняя',
    'upper': 'верхняя',
    'upper-side': 'верхняя боковая',
    'lower-side': 'нижняя боковая',
}


@lab3.route('/lab3/ticket')
def ticket():
    # Первый заход на страницу: параметров нет, показываем пустую форму
    if not request.args:
        return render_template('lab3/ticket_form.html',
                               errors={}, data={}, shelves=shelves)

    Data = {
        'fio': request.args.get('fio', '').strip(),
        'shelf': request.args.get('shelf', ''),
        'age': request.args.get('age', '').strip(),
        'departure': request.args.get('departure', '').strip(),
        'destination': request.args.get('destination', '').strip(),
        'date': request.args.get('date', ''),
        # флажки: если отмечены, приходит 'on', иначе параметра нет
        'linen': request.args.get('linen') == 'on',
        'baggage': request.args.get('baggage') == 'on',
        'insurance': request.args.get('insurance') == 'on',
    }

    # Валидация: все поля непустые, возраст от 1 до 120
    errors = {}
    for field in ('fio', 'departure', 'destination', 'date'):
        if data[field] == '':
            errors[field] = 'Заполните поле!'

    if data['shelf'] not in shelves:
        errors['shelf'] = 'Выберите полку!'

    Age = None
    if data['age'] == '':
        errors['age'] = 'Заполните поле!'
    else:
        try:
            Age = int(data['age'])
        except ValueError:
            errors['age'] = 'Возраст должен быть числом!'
        else:
            if age < 1 or age > 120:
                errors['age'] = 'Возраст должен быть от 1 до 120 лет!'

    # Есть ошибки: снова показываем форму с введёнными значениями
    if errors:
        return render_template('lab3/ticket_form.html',
                               errors=errors, data=data, shelves=shelves)

    # Расчёт цены
    Is_child = age < 18
    Price = 700 if is_child else 1000
    if data['shelf'] in ('lower', 'lower-side'):
        Price += 100
    if data['linen']:
        Price += 75
    if data['baggage']:
        Price += 250
    if data['insurance']:
        Price += 150

    return render_template('lab3/ticket.html',
                           Data=data, age=age, is_child=is_child, price=price,
                           Shelf_title=shelves[data['shelf']])



@lab3.route('/lab3/clear_settings')
def clear_settings():
    resp = make_response(redirect('/lab3/settings'))
    resp.delete_cookie('color')
    resp.delete_cookie('bg_color')
    resp.delete_cookie('font_size')
    resp.delete_cookie('font_style')
    return resp



