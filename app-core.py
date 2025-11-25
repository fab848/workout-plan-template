from groq import Groq
from dotenv import load_dotenv
from faicons import icon_svg
from shiny import App, Inputs, reactive, render, ui
import os
import markdown2
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from io import BytesIO
import re

_ = load_dotenv()

# Cargamos la Api KEY y Configuraramos Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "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")

# Se crea el cliente para hacer solicitudes a Groq
client = Groq(api_key=GROQ_API_KEY)

# FUNCIÓN PARA GENERAR EL PLAN
async def get_workout_plan(prompt: str):
    """Obtener plan de entrenamiento con pesas usando Groq"""
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": """Eres un entrenador especializado en entrenamiento con pesas y musculacion. 
                    Genera planes de entrenamiento detallados en español usando Markdown.
                    Enfocate exclusivamente en ejercicios con pesas, maquinas y equipo de gym.
                    Estructura el plan: Objetivo especifico, Calentamiento, Ejercicios con series y repeticiones, 
                    Descansos entre series, Consejos de tecnica y seguridad."""
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=1024,
            stream=False
        )
        
        return chat_completion.choices[0].message.content
        
    except Exception as e:
        return f"Error: {str(e)}"

# Estilos personalizados con colores pastel
custom_css = """
/* Colores pastel para la aplicación */
:root {
  --pastel-blue: #a8d8ea;
  --pastel-green: #c7f0db;
  --pastel-purple: #d8c3e8;
  --pastel-pink: #f8c8dc;
  --pastel-orange: #ffd8be;
  --pastel-yellow: #fff9c9;
  --pastel-lavender: #e6e6fa;
}

/* Sidebar con gradiente pastel */
.sidebar {
  background: linear-gradient(135deg, var(--pastel-blue), var(--pastel-lavender)) !important;
  border-right: 3px solid var(--pastel-purple) !important;
}

/* Tarjetas con colores pastel */
.card {
  background: linear-gradient(135deg, var(--pastel-green), var(--pastel-yellow)) !important;
  border: 2px solid var(--pastel-blue) !important;
  border-radius: 15px !important;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1) !important;
}

/* Botones con colores pastel */
.btn-primary {
  background: linear-gradient(135deg, var(--pastel-purple), var(--pastel-pink)) !important;
  border: 2px solid var(--pastel-purple) !important;
  color: #333 !important;
  border-radius: 25px !important;
  font-weight: bold !important;
}

.btn-primary:hover {
  background: linear-gradient(135deg, var(--pastel-pink), var(--pastel-purple)) !important;
  transform: translateY(-2px) !important;
  transition: all 0.3s ease !important;
}

/* Inputs con estilo pastel */
.form-control, .selectize-input {
  background-color: var(--pastel-yellow) !important;
  border: 2px solid var(--pastel-orange) !important;
  border-radius: 10px !important;
}

.form-control:focus, .selectize-input.focus {
  background-color: var(--pastel-green) !important;
  border-color: var(--pastel-blue) !important;
  box-shadow: 0 0 0 0.2rem rgba(168, 216, 234, 0.25) !important;
}

/* Sliders con colores pastel */
.irs-bar {
  background: linear-gradient(to right, var(--pastel-purple), var(--pastel-pink)) !important;
}

.irs-from, .irs-to, .irs-single {
  background: var(--pastel-blue) !important;
  color: #333 !important;
}

/* Header con gradiente pastel */
.navbar {
  background: linear-gradient(135deg, var(--pastel-blue), var(--pastel-green)) !important;
  border-bottom: 3px solid var(--pastel-purple) !important;
}

/* Botón de descarga */
.btn-success {
  background: linear-gradient(135deg, var(--pastel-green), #a8e6cf) !important;
  border: 2px solid var(--pastel-green) !important;
  color: #333 !important;
  border-radius: 25px !important;
  font-weight: bold !important;
}

.btn-success:hover {
  background: linear-gradient(135deg, #a8e6cf, var(--pastel-green)) !important;
  transform: translateY(-2px) !important;
}

/* Efectos hover para tarjetas */
.card:hover {
  transform: translateY(-5px) !important;
  transition: all 0.3s ease !important;
  box-shadow: 0 8px 25px rgba(0,0,0,0.15) !important;
}

/* Estilo para los labels */
.control-label {
  color: #5a5a5a !important;
  font-weight: 600 !important;
  margin-bottom: 8px !important;
}

/* Estilo para el área de texto */
textarea {
  background-color: var(--pastel-yellow) !important;
  border: 2px solid var(--pastel-orange) !important;
  border-radius: 10px !important;
  min-height: 80px !important;
}
"""
# DISEÑO DE LA INTERFAZ (UI)
app_ui = ui.page_sidebar(
    ui.sidebar(
        ui.h2("🏋️ Configuración de Entrenamiento con Pesas", 
              style="color: #5a5a5a; text-align: center; margin-bottom: 20px;"),
        ui.input_select(
            "muscle_group",
            "Grupo Muscular Principal",
            {
                "upper_body": "💪 Tren Superior Completo",
                "chest": "🏋️ Pectoral",
                "back": "🔙 Espalda", 
                "legs": "🦵 Piernas",
                "shoulders": "📐 Hombros",
                "arms": "💪 Brazos",
                "full_body": "👤 Cuerpo Completo"
            }
        ),
        ui.input_select(
            "goal",
            "Objetivo de Entrenamiento",
            {
                "hypertrophy": "📈 Hipertrofia (Volumen)",
                "strength": "⚡ Fuerza Máxima",
                "endurance": "🔄 Resistencia Muscular",
                "definition": "🎯 Definición"
            }
        ),
        ui.input_selectize(
            "equipment",
            "Equipamento Disponible",
            [
                "Barra Olímpica", "Mancuernas", "Banco de Press", 
                "Máquina Smith", "Poleas", "Máquinas de Gym",
                "Barras Dominadas", "Kettlebells", "Discos y Pesas"
            ],
            multiple=True,
            selected=["Barra Olímpica", "Mancuernas", "Banco de Press"],
        ),
        ui.input_slider("experience", "Nivel de Experiencia", min=1, max=10, value=5),
        ui.input_slider(
            "duration", "Duración del Entrenamiento (minutos)", min=45, max=120, step=5, value=60
        ),
        ui.input_slider(
            "days_per_week", "Días de Entrenamiento por Semana", min=3, max=6, value=4
        ),
        ui.input_numeric("weight", "Peso Corporal (kg)", value=70, min=40, max=150),
        ui.input_text_area(
            "injuries",
            "Lesiones o Limitaciones",
            placeholder="Ejemplo: lesión de hombro, problemas de rodilla..."
        ),
        ui.input_task_button(
            "generate", 
            "✨ Generar Plan de Pesas", 
            icon=icon_svg("dumbbell")
        ),
        ui.output_ui("download_ui"),
        open={"mobile": "always-above"},
        style="padding: 20px;"
    ),
     # Cargar los estilos CSS dentro del <head>
    ui.tags.head(ui.tags.style(custom_css)),

    # Tarjeta donde aparecerá el plan generado
    ui.card(
        ui.card_header(
            "📋 Tu Plan de Entrenamiento con Pesas",
            style="font-size: 1.5em; text-align: center; color: #5a5a5a;"
        ),
        ui.output_ui("workout_output"),
        style="margin: 20px; min-height: 500px;"
    ),
    title=ui.tags.span("🏋️ Generador de Planes de Entrenamiento con Pesas", 
                      style="color: #5a5a5a; font-weight: bold;"),
    fillable=True,
)
# LÓGICA DEL SERVIDOR
def server(input: Inputs):
    workout_text = reactive.Value(
        "Bienvenido al Generador de Planes de Entrenamiento con Pesas. "
        "Configura tus preferencias en el panel lateral y haz clic en 'Generar Plan de Pesas' "
        "para obtener un programa personalizado de entrenamiento con pesas."
    )
    
    @reactive.effect
    @reactive.event(input.generate)
    async def _():
        workout_text.set("Generando tu plan personalizado de entrenamiento con pesas...")
        
        prompt = f"""
        Genera un plan de entrenamiento con pesas profesional y detallado.

        INFORMACION DEL USUARIO:
        - Grupo muscular principal: {input.muscle_group()}
        - Objetivo: {input.goal()}
        - Duracion del entrenamiento: {input.duration()} minutos
        - Nivel de experiencia: {input.experience()}/10
        - Dias de entrenamiento por semana: {input.days_per_week()}
        - Peso corporal: {input.weight()} kg
        - Equipamento disponible: {", ".join(input.equipment())}
        - Lesiones o limitaciones: {input.injuries() or "Ninguna"}

        ESTRUCTURA REQUERIDA DEL PLAN:
        ## OBJETIVO ESPECIFICO
        ## CALENTAMIENTO ESPECIFICO
        ## EJERCICIOS PRINCIPALES
          (Para cada ejercicio incluir: series, repeticiones, descanso entre series, peso sugerido)
        ## EJERCICIOS COMPLEMENTARIOS
        ## ENFRIAMIENTO Y ESTIRAMIENTOS
        ## CONSEJOS DE TECNICA Y SEGURIDAD

        Enfocate exclusivamente en ejercicios con pesas. Se muy especifico con los pesos sugeridos basandote en el nivel de experiencia y peso corporal.
        Usa terminologia profesional de culturismo y entrenamiento con pesas.
        """
        # Llamar a la IA
        try:
            result = await get_workout_plan(prompt)
            workout_text.set(result)
        except Exception as e:
            workout_text.set(f"Error al generar el plan: {str(e)}")
    
    @render.ui
    def workout_output():
        return ui.markdown(workout_text())
    
    # Mostrar botones de descarga si ya se generó un plan válido
    @render.ui
    def download_ui():
        content = workout_text()
        if (content and 
            "Generando tu plan" not in content and 
            "Bienvenido" not in content and 
            "Error" not in content):
            return ui.div(
                ui.download_button("download_md", "📥 Descargar MD", class_="btn-success me-2"),
                ui.download_button("download_pdf", "📄 Descargar PDF", class_="btn-success"),
                style="display: flex; gap: 10px; margin-top: 10px;"
            )
        return None
    
    # Lógica para descargar el archivo en formato .md
    @render.download(
        filename=lambda: f"plan_pesas_{input.muscle_group()}_{input.goal()}.md"
    )
    def download_md():
        yield workout_text()
    
    # Lógica para descargar el archivo en formato .pdf
    @render.download(
        filename=lambda: f"plan_pesas_{input.muscle_group()}_{input.goal()}.pdf"
    )
    def download_pdf():
        content = workout_text()
        
        # Crear buffer de bytes para el PDF
        buffer = BytesIO()
        
        # Crear documento PDF
        doc = SimpleDocTemplate(buffer, pagesize=letter,
                                rightMargin=72, leftMargin=72,
                                topMargin=72, bottomMargin=18)
        
        # Estilos
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor='#2c3e50',
            spaceAfter=30,
            alignment=TA_CENTER
        )
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor='#3498db',
            spaceAfter=12,
            spaceBefore=12
        )
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=11,
            leading=14
        )
        
        # Lista de elementos para el PDF
        story = []
        
        # Título principal
        story.append(Paragraph("🏋️ Plan de Entrenamiento con Pesas", title_style))
        story.append(Spacer(1, 12))
        
        # Procesar contenido markdown
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                story.append(Spacer(1, 6))
                continue
            
            # Encabezados nivel 2
            if line.startswith('## '):
                text = line.replace('## ', '')
                story.append(Paragraph(text, heading_style))
            # Encabezados nivel 3
            elif line.startswith('### '):
                text = line.replace('### ', '')
                story.append(Paragraph(f"<b>{text}</b>", normal_style))
            # Items de lista
            elif line.startswith('- ') or line.startswith('* '):
                text = line[2:]
                # Procesar negritas
                text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
                story.append(Paragraph(f"• {text}", normal_style))
            # Texto normal
            else:
                # Procesar negritas
                text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)
                if text:
                    story.append(Paragraph(text, normal_style))
        
        # Generar PDF
        doc.build(story)
        
        # Obtener bytes del PDF
        pdf_bytes = buffer.getvalue()
        buffer.close()
        
        yield pdf_bytes

# EJECUCIÓN DE LA APP
app = App(app_ui, server)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8001))
    print(f"Aplicacion ejecutandose en: http://localhost:{port}")
    app.run(port=port)