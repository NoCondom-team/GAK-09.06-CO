#!/usr/bin/env python3
import re
from build_content import load_paragraphs, build_content, get_title, get_comments

INDEX_PATH = "/workspace/index.html"

COMMENTS_META = [
    ("ava_w50.jpg", False, False),
    ("ava_m_002.jpg", False, False),
    ("ava_w61.jpg", False, False),
    ("ava_m1.jpg", False, False),
    ("ava_w9.jpg", False, False),
    ("ava_w30.jpg", False, False),
    ("ava_w36.jpg", True, False),
    ("ava_w18.jpg", True, False),
    ("ava_w17.jpg", False, False),
    ("ava_w22.jpg", False, False),
    ("ava_w67.jpg", False, False),
    ("ava_m3.jpg", False, False),
    ("ava_m1.jpg", True, False),
    ("ava_w6.jpg", False, False),
    ("ava_m23.jpg", True, False),
    ("ava_w12.jpg", False, False),
]


def build_comment_block(idx, name, text, avatar, is_answer):
    answer_class = ' class="row-y-item answer"' if is_answer else ' class="row-y-item"'
    return f'''													<div{answer_class} data-name="div-c{idx}">
														<div class="info" data-name="div-info{idx}">
															<div class="pg" data-name="div-pg{idx}">
																<div class="coment_ava" data-name="div-ava{idx}">
																	<img src="{avatar}" />
																</div>
																<p data-name="p-{idx}">
																	<span class="name" data-name="span-name{idx}">{name}
																		<span class="startdate date-6" format="day rus year" daysago="7"
																			data-name="span-date{idx}"><span offset="0"
																				class="alx-date"></span></span></span>
																	{text}
																</p>
															</div>
														</div>
													</div>
'''


def main():
    paras = load_paragraphs()
    content = build_content(paras)
    title = get_title(paras)
    comments = get_comments(paras)

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    html = html.replace("Відчепись!", "¡Lárgate!")

    html = re.sub(
        r"<title>.*?</title>",
        f"<title>{title}</title>",
        html,
        count=1,
        flags=re.DOTALL,
    )

    html = re.sub(
        r'(<span style="color: black !important;">\s*).*?(\s*</span>\s*<span id="oneform"></span>)',
        lambda m: m.group(1) + content + m.group(2),
        html,
        count=1,
        flags=re.DOTALL,
    )

  # Form Spanish
    replacements = [
        ("програма № 2 –", "programa n.º 2 –"),
        ("за\n                                                                                            <strike>", "por\n                                                                                            <strike>"),
        ('Замовити\n                                                        "Gota Africana"', 'Pedir\n                                                        "Gota Africana"'),
        ("Офіційна форма замовлення", "Formulario oficial de pedido"),
        ("Заповніть форму, щоб\n                                                                                    замовити",
         "Complete el formulario para\n                                                                                    pedir"),
        ("Maxeron", "Gota Africana"),
        ("<strike>1100.00 UAH</strike>", "<strike>350 000 COP</strike>"),
        ("<b>0.00 UAH</b>", "<b>149 000 COP</b>"),
        ("у межах Національної програми чоловічого здоров'я",
         "dentro del Programa Nacional de Salud Masculina"),
        ("Отримайте", "Obtenga"),
        ("Впишіть своє ім'я\n                                                                                            та номер мобільного телефону нижче\n                                                                                            і натисніть кнопку\n                                                                                            ОТРИМАТИ",
         "Escriba su nombre\n                                                                                            y número de teléfono móvil abajo\n                                                                                            y pulse el botón\n                                                                                            PEDIR"),
        ("Ваше ім'я:", "Su nombre:"),
        ('placeholder="Ваше ім\'я"', 'placeholder="Su nombre"'),
        ("Ваш номер мобільного телефону:", "Su número de teléfono móvil:"),
        ('placeholder="Ваш номер мобільного телефону"', 'placeholder="Su número de teléfono móvil"'),
        ('value="+380"  maxlength="13"  placeholder="+380XXXXXXXXX"', 'value="+57" maxlength="13" placeholder="+57XXXXXXXXXX"'),
        ("ОТРИМАТИ", "PEDIR"),
        ("ДОДАНО", "AÑADIDO"),
        ("ПРИМІТКА РЕДАКЦІЇ:", "NOTA DEL EDITOR:"),
        ("Важлива новина!", "¡Noticia importante!"),
        ("Через нестачу фінансування,\n\t\t\t\t\t\t\t\t\t\t\t\t\tперіод дії пільгової програми\n\t\t\t\t\t\t\t\t\t\t\t\t\tтриватиме до",
         "Por falta de financiación,\n\t\t\t\t\t\t\t\t\t\t\t\t\tel período del programa preferencial\n\t\t\t\t\t\t\t\t\t\t\t\t\tserá válido hasta"),
        ("включно, після чого поширення", "inclusive; después la distribución de"),
        ("буде призупинено\n\t\t\t\t\t\t\t\t\t\t\t\t\tна невизначений термін. Форма\n\t\t\t\t\t\t\t\t\t\t\t\t\tпрямого замовлення закриється\n\t\t\t\t\t\t\t\t\t\t\t\t\tзавтра. До цього часу будь-хто\n\t\t\t\t\t\t\t\t\t\t\t\t\tможе отримати",
         "se suspenderá\n\t\t\t\t\t\t\t\t\t\t\t\t\tpor tiempo indefinido. El formulario\n\t\t\t\t\t\t\t\t\t\t\t\t\tde pedido directo se cerrará\n\t\t\t\t\t\t\t\t\t\t\t\t\tmañana. Hasta entonces cualquiera\n\t\t\t\t\t\t\t\t\t\t\t\t\tpuede obtener"),
        ("лише за", "solo por"),
        ("Коментар:", "Comentario:"),
        ('Замовити\n                                                        "Maxeron"', 'Pedir\n                                                        "Gota Africana"'),
        ("0.00 UAH", "149 000 COP"),
        ("0 грн", "149 000 COP"),
        ("Україн", "Colombian"),
        ("україн", "colombian"),
        ("гривень", "pesos"),
        ("гривні", "pesos"),
        ("грн", "COP"),
        ("Нової Пошти/Укрпошти", "Servientrega / Inter Rapidísimo"),
        ("Нової пошти чи Укрпошти", "Servientrega o Inter Rapidísimo"),
        ("по всій Україні", "en toda Colombia"),
        ("Шкіряк", "Jaramillo"),
        ("Мазур", "Julio Sánchez Cristo"),
    ]
    for old, new in replacements:
        html = html.replace(old, new)

    comments_html = ""
    for i, ((name, text), (avatar, is_answer, _)) in enumerate(zip(comments, COMMENTS_META)):
        comments_html += build_comment_block(i, name, text, avatar, is_answer)

    html = re.sub(
        r'(<div id="comments" data-name="div-4o5knr8aa">\s*<h3 class="spoint".*?</h3>\s*).*?(\s*</div>\s*<center>\s*<a class="obutton")',
        lambda m: m.group(1) + comments_html + m.group(2),
        html,
        count=1,
        flags=re.DOTALL,
    )

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print("Patched index.html successfully")
    print("Title length:", len(title))
    print("Comments:", len(comments))


if __name__ == "__main__":
    main()
