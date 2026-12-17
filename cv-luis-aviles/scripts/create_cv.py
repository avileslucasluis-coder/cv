from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, PageBreak, Table, TableStyle, Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist/assets/CV_Luis_Aviles.pdf'
FONT = ROOT / 'scripts/fonts'
pdfmetrics.registerFont(TTFont('CVSans', str(FONT / 'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('CVSansBold', str(FONT / 'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('CVSans', normal='CVSans', bold='CVSansBold', italic='CVSans', boldItalic='CVSansBold')
INK = colors.HexColor('#152b43')
BLUE = colors.HexColor('#193D68')
MUTED = colors.HexColor('#4a5a6b')
styles = {
    'name': ParagraphStyle('name', fontName='CVSansBold', fontSize=18, leading=22, textColor=INK, spaceAfter=4),
    'role': ParagraphStyle('role', fontName='CVSans', fontSize=11, leading=16, textColor=BLUE, spaceAfter=6),
    'contact': ParagraphStyle('contact', fontName='CVSans', fontSize=9, leading=13, textColor=MUTED, spaceAfter=10),
    'section': ParagraphStyle('section', fontName='CVSansBold', fontSize=9.7, leading=14, textColor=BLUE, spaceBefore=7, spaceAfter=3),
    'body': ParagraphStyle('body', fontName='CVSans', fontSize=9.2, leading=12.4, textColor=INK, spaceAfter=4),
    'job': ParagraphStyle('job', fontName='CVSansBold', fontSize=9.7, leading=14, textColor=INK, spaceBefore=5, spaceAfter=2),
    'meta': ParagraphStyle('meta', fontName='CVSans', fontSize=8.9, leading=13, textColor=MUTED, spaceAfter=4),
    'bullet': ParagraphStyle('bullet', fontName='CVSans', fontSize=9.3, leading=13.5, textColor=INK, leftIndent=10, firstLineIndent=-8, spaceAfter=2),
}
story=[]
def p(text, style='body'):
    story.append(Paragraph(text, styles[style]))
def section(text): p(text, 'section')
def job(role, company, date, bullets):
    group=[Paragraph(role + ' | ' + company, styles['job']), Paragraph(date, styles['meta'])]
    group += [Paragraph('• ' + text, styles['bullet']) for text in bullets]
    story.append(KeepTogether(group))

photo = Image(str(ROOT / 'dist/assets/luis-aviles.jpg'), width=75, height=92, kind='proportional')
header = Table([[[
    Paragraph('LUIS ENRIQUE AVILES LUCAS', styles['name']),
    Paragraph('DESARROLLADOR DE SOFTWARE JUNIOR', styles['role']),
    Paragraph('Guayaquil, Ecuador | 0969951379 · 0956196349<br/>avileslucasluis@gmail.com<br/><link href="https://github.com/avileslucasluis-coder">github.com/avileslucasluis-coder</link>', styles['contact'])
], photo]], colWidths=[420, 77])
header.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LINEBELOW',(0,0),(-1,-1),1.4,BLUE),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
story.append(header)
section('PERFIL PROFESIONAL')
p('Estudiante de Tecnología en Desarrollo de Software con experiencia en proyectos académicos y personales de aplicaciones web y móviles, APIs REST, bases de datos y automatización empresarial. Mi trayectoria en contabilidad, administración y bodega me permite comprender procesos operativos y traducirlos en soluciones digitales. Interés en desarrollo backend, full stack y soporte de aplicaciones.')
section('COMPETENCIAS TÉCNICAS')
p('<b>Backend:</b> Python, FastAPI, TypeScript, NestJS; Java 17, Spring Boot, JPA y GraphQL (formación académica).')
p('<b>Frontend y móvil:</b> Flutter, Dart, React, Vite, Next.js, HTML, CSS y JavaScript.')
p('<b>Datos:</b> PostgreSQL, SQL, SQLite, Prisma y SQLModel.')
p('<b>Seguridad y calidad:</b> JWT, control de acceso por roles, validación de datos, pruebas unitarias, integración y end-to-end.')
p('<b>Herramientas:</b> Git, GitHub, GitHub Actions, Docker, Postman, Swagger y VS Code.')
section('PROYECTOS DESTACADOS')
p('<b>01 | Sistema integral de inventario y mantenimiento</b>', 'job')
p('Flutter, Dart, NestJS, TypeScript, Prisma, PostgreSQL, Docker', 'meta')
p('• Gestión de productos, equipos, categorías, órdenes preventivas y correctivas y movimientos de inventario.<br/>• Control de existencias mediante transacciones, validación de stock y permisos de administrador y bodeguero.<br/>• Arquitectura cliente-servidor, API REST, JWT y documentación Swagger.<br/>• GitHub Actions registra análisis, compilación web y pruebas exitosas del frontend y backend.')
p('<link href="https://github.com/avileslucasluis-coder/App-mantenimiento" color="#315bda">Código de la aplicación</link> | <link href="https://github.com/avileslucasluis-coder/api-mantenimiento" color="#315bda">Código de la API</link>', 'meta')
p('<b>02 | Sistema de registro de personal</b>', 'job')
p('Python, FastAPI, React, Vite, SQLModel', 'meta')
p('• Registro de jornadas, entradas, salidas, almuerzos y centros de costo.<br/>• Operaciones CRUD, filtros e importación de Excel y exportación de reportes en Excel y PDF.')
p('<link href="https://github.com/avileslucasluis-coder/registro-personal" color="#315bda">Repositorio del proyecto</link>', 'meta')
p('<b>03 | Portafolio empresarial de pintura en altura</b>', 'job')
p('Next.js | Sitio de servicios, galería de proyectos y panel administrativo. <link href="https://github.com/avileslucasluis-coder/PINTURA-ALTURA" color="#315bda">Repositorio</link>')
story.append(PageBreak())
p('LUIS ENRIQUE AVILES LUCAS', 'name')
p('EXPERIENCIA PROFESIONAL Y FORMACIÓN', 'role')
section('EXPERIENCIA LABORAL')
job('Asistente contable / Apoyo en bodega', 'PALET CORP S.A.', 'Febrero 2025 – Diciembre 2025', [
    'Registro y control de facturas y retenciones de compras y ventas.',
    'Manejo de caja chica, control de chequeras y revisión de cuentas por pagar y cobrar.',
    'Control de inventarios, entradas y salidas de equipos y suministros, revisión de herramientas y organización de materiales.'
])
job('Auxiliar de limpieza', 'Tu pintor Luis', 'Julio 2023 – Diciembre 2024', [
    'Preparación de superficies, apoyo con materiales, mantenimiento de herramientas y organización del área de trabajo.'
])
job('Pasante administrativo', 'PALET CORP S.A.', 'Agosto 2022', [
    'Digitalización, registro de facturas y organización de documentación administrativa y del personal.',
    'Elaboración de plantillas y formatos para procesos administrativos.'
])
section('FORMACIÓN ACADÉMICA')
p('<b>Tecnología en Desarrollo de Software | En curso</b><br/>Instituto Tecnológico Almirante Illingworth')
p('<b>Bachiller Técnico en Informática</b><br/>Escuela Particular La Consolata | 2014–2022')
section('PROYECTOS ACADÉMICOS COMPLEMENTARIOS')
p('<b>APIs de gestión académica:</b> Java 17, Spring Boot, GraphQL, JPA y H2. Consultas, mutaciones, matrículas y reportes.')
p('<b>Seguridad de aplicaciones:</b> autenticación JWT, roles, endpoints protegidos y pruebas con Postman.')
section('CAPACITACIÓN COMPLEMENTARIA')
p('<b>Python (Dominio Medio – Avanzado)</b> | Universidad Estatal de Milagro<br/><b>Contabilidad, Tributación y Laboral</b> | Visión Empresarial')
section('IDIOMAS Y HABILIDADES TRANSVERSALES')
p('<b>Inglés:</b> nivel intermedio. <b>Ofimática:</b> Excel, Word y PowerPoint.<br/><b>Competencias:</b> organización, resolución de problemas, responsabilidad, trabajo en equipo y aprendizaje continuo.')
section('REFERENCIAS PROFESIONALES')
p('Lic. Dayana Denisse Lucas Haro — Contadora, PALET CORP S.A.<br/>Arq. Andrea Panchana — Arquitecta<br/>Ing. Hamilton Jaramillo — Ingeniero Comercial')
section('DISPONIBILIDAD')
p('Tiempo completo, horario diurno, de lunes a viernes. Modalidad presencial en Guayaquil o remota desde Ecuador. Referencias laborales disponibles a solicitud.')

doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=43, rightMargin=43, topMargin=32, bottomMargin=30,
    title='CV | Luis Enrique Aviles Lucas', author='Luis Enrique Aviles Lucas', subject='Desarrollo de software junior')
def page_decoration(canvas, doc):
    canvas.setFillColor(BLUE)
    canvas.rect(0, A4[1]-10, A4[0], 10, fill=1, stroke=0)
    canvas.setStrokeColor(colors.HexColor('#dfe5eb'))
    canvas.setLineWidth(0.5)
    canvas.line(43, 28, A4[0]-43, 28)
    canvas.setFont('CVSans', 8)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(A4[0]-43, 17, f'{doc.page}')
doc.build(story, onFirstPage=page_decoration, onLaterPages=page_decoration)
print(OUT)
