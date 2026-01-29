"""
Generador de Reporte en Word con los Resultados del Bot
Crea un documento Word con ejemplos de ejecución y resultados
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import json
from bot_asistente_viajes import procesar_mensaje_directo

def crear_reporte_word():
    """Genera un documento Word con los resultados del bot"""
    
    # Crear documento
    doc = Document()
    
    # Configurar márgenes
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # TÍTULO PRINCIPAL
    titulo = doc.add_heading('Bot Asistente Virtual de Viajes', 0)
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Subtítulo
    subtitulo = doc.add_heading('Resultados de Procesamiento', 2)
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Información del proyecto
    doc.add_paragraph()
    info = doc.add_paragraph()
    info.add_run('Proyecto: ').bold = True
    info.add_run('Bot Asistente de Viajes con NLP e Integración API\n')
    info.add_run('Fecha: ').bold = True
    info.add_run('Enero 2026\n')
    info.add_run('Tecnologías: ').bold = True
    info.add_run('Python, spaCy, Requests, Air-Port-Codes API')
    
    doc.add_page_break()
    
    # CASOS DE PRUEBA
    doc.add_heading('Casos de Prueba y Resultados', 1)
    
    mensajes_prueba = [
        "Comprar tres billetes para el 15 de octubre con Iberia de Quito a Madrid",
        "Quiero 2 billetes de Madrid a Frankfurt en Septiembre",
        "Necesito comprar un billete a Madrid el 5 de Agosto",
        "Billete barato AirEuropa de Madrid a Sevilla",
        "Quiero ir a Roma desde Barcelona el 20 de julio"
    ]
    
    for i, mensaje in enumerate(mensajes_prueba, 1):
        # Título del caso
        doc.add_heading(f'Caso de Prueba {i}', 2)
        
        # Mensaje de entrada
        p_msg = doc.add_paragraph()
        p_msg.add_run('Mensaje del Usuario:\n').bold = True
        p_msg.add_run(f'"{mensaje}"')
        p_msg_format = p_msg.runs[1]
        p_msg_format.italic = True
        p_msg_format.font.color.rgb = RGBColor(0, 51, 102)
        
        # Procesar mensaje
        try:
            info_basica, json_final = procesar_mensaje_directo(mensaje)
            
            # JSON Básico
            doc.add_paragraph()
            p_basico = doc.add_paragraph()
            p_basico.add_run('Información Básica Extraída (JSON):\n').bold = True
            json_basico_str = json.dumps(info_basica, indent=2, ensure_ascii=False)
            run_basico = p_basico.add_run(json_basico_str)
            run_basico.font.name = 'Courier New'
            run_basico.font.size = Pt(9)
            run_basico.font.color.rgb = RGBColor(0, 100, 0)
            
            # Detalles extraídos
            doc.add_paragraph()
            detalles = doc.add_paragraph()
            detalles.add_run('Campos Detectados:\n').bold = True
            
            if info_basica.get('origen'):
                detalles.add_run(f"  • Origen: {info_basica['origen']}\n")
            if info_basica.get('destino'):
                detalles.add_run(f"  • Destino: {info_basica['destino']}\n")
            if info_basica.get('fecha'):
                detalles.add_run(f"  • Fecha: {info_basica['fecha']}\n")
            if info_basica.get('cantidad'):
                detalles.add_run(f"  • Cantidad: {info_basica['cantidad']} billete(s)\n")
            if info_basica.get('aerolínea'):
                detalles.add_run(f"  • Aerolínea: {info_basica['aerolínea']}\n")
            
            # JSON Final con IATA
            doc.add_paragraph()
            p_final = doc.add_paragraph()
            p_final.add_run('JSON Final con Códigos IATA:\n').bold = True
            json_final_str = json.dumps(json_final, indent=2, ensure_ascii=False)
            run_final = p_final.add_run(json_final_str)
            run_final.font.name = 'Courier New'
            run_final.font.size = Pt(9)
            run_final.font.color.rgb = RGBColor(0, 0, 139)
            
            # Códigos IATA obtenidos
            if 'IATA_from' in json_final or 'IATA_to' in json_final:
                doc.add_paragraph()
                iata_info = doc.add_paragraph()
                iata_info.add_run('Códigos IATA Obtenidos:\n').bold = True
                if 'IATA_from' in json_final:
                    iata_info.add_run(f"  • {info_basica.get('origen', 'Origen')} → {json_final['IATA_from']}\n")
                if 'IATA_to' in json_final:
                    iata_info.add_run(f"  • {info_basica.get('destino', 'Destino')} → {json_final['IATA_to']}\n")
            
            # Mensaje de confirmación
            if info_basica.get('destino') and info_basica.get('origen'):
                doc.add_paragraph()
                conf = doc.add_paragraph()
                conf.add_run('Mensaje de Confirmación:\n').bold = True
                fecha_str = info_basica['fecha'] if info_basica.get('fecha') else "la fecha indicada"
                aerolinea_str = f"con {info_basica['aerolínea']}" if info_basica.get('aerolínea') else ""
                mensaje_conf = f"Perfecto, comienzo la búsqueda de tu viaje a {info_basica['destino']} desde {info_basica['origen']} para el {fecha_str} {aerolinea_str}."
                run_conf = conf.add_run(mensaje_conf)
                run_conf.italic = True
                run_conf.font.color.rgb = RGBColor(0, 128, 0)
            
        except Exception as e:
            doc.add_paragraph(f"Error al procesar: {str(e)}")
        
        # Separador
        doc.add_paragraph('_' * 80)
        doc.add_paragraph()
    
    # PÁGINA DE ESPECIFICACIONES TÉCNICAS
    doc.add_page_break()
    doc.add_heading('Especificaciones Técnicas', 1)
    
    # Formato de JSON requerido
    doc.add_heading('Formato JSON Requerido', 2)
    
    doc.add_paragraph('JSON Básico (Información Extraída):')
    ejemplo_basico = {
        "origen": "Quito",
        "destino": "Madrid",
        "fecha": "15 de octubre",
        "cantidad": "3",
        "aerolínea": "Iberia"
    }
    p_ej_basico = doc.add_paragraph(json.dumps(ejemplo_basico, indent=2, ensure_ascii=False))
    p_ej_basico.runs[0].font.name = 'Courier New'
    p_ej_basico.runs[0].font.size = Pt(9)
    
    doc.add_paragraph()
    doc.add_paragraph('JSON Final (Con Códigos IATA):')
    ejemplo_final = {
        "origen": "Quito",
        "destino": "Madrid",
        "IATA_from": "UIO",
        "IATA_to": "MAD",
        "fecha": "15-10-2026",
        "pax": 3,
        "aerolínea": "Iberia"
    }
    p_ej_final = doc.add_paragraph(json.dumps(ejemplo_final, indent=2, ensure_ascii=False))
    p_ej_final.runs[0].font.name = 'Courier New'
    p_ej_final.runs[0].font.size = Pt(9)
    
    # Descripción de campos
    doc.add_paragraph()
    doc.add_heading('Descripción de Campos', 3)
    
    tabla = doc.add_table(rows=7, cols=3)
    tabla.style = 'Light Grid Accent 1'
    
    # Encabezados
    hdr_cells = tabla.rows[0].cells
    hdr_cells[0].text = 'Campo'
    hdr_cells[1].text = 'Tipo'
    hdr_cells[2].text = 'Descripción'
    
    # Datos
    datos = [
        ['origen', 'String', 'Nombre de la ciudad de origen'],
        ['destino', 'String', 'Nombre de la ciudad de destino'],
        ['IATA_from', 'String (3 chars)', 'Código IATA del aeropuerto de origen'],
        ['IATA_to', 'String (3 chars)', 'Código IATA del aeropuerto de destino'],
        ['fecha', 'String (dd-mm-yyyy)', 'Fecha del viaje'],
        ['pax', 'Integer', 'Número de pasajeros']
    ]
    
    for i, (campo, tipo, desc) in enumerate(datos, 1):
        cells = tabla.rows[i].cells
        cells[0].text = campo
        cells[1].text = tipo
        cells[2].text = desc
    
    # Tecnologías utilizadas
    doc.add_page_break()
    doc.add_heading('Tecnologías Utilizadas', 1)
    
    techs = doc.add_paragraph()
    techs.add_run('Lenguaje de Programación:\n').bold = True
    techs.add_run('  • Python 3.7+\n\n')
    
    techs.add_run('Bibliotecas:\n').bold = True
    techs.add_run('  • spaCy: Procesamiento de Lenguaje Natural (NLP)\n')
    techs.add_run('  • Requests: Llamadas HTTP a API\n')
    techs.add_run('  • re (Regex): Extracción de patrones de texto\n')
    techs.add_run('  • json: Manipulación de datos JSON\n\n')
    
    techs.add_run('API Externa:\n').bold = True
    techs.add_run('  • Air-Port-Codes API: Obtención de códigos IATA\n')
    techs.add_run('  • API Key: 7e7e62789b\n\n')
    
    techs.add_run('Control de Versiones:\n').bold = True
    techs.add_run('  • Git & GitHub\n')
    
    # Funcionalidades
    doc.add_heading('Funcionalidades Implementadas', 1)
    
    func = doc.add_paragraph()
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Asistente virtual interactivo\n')
    
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Extracción de información mediante NLP\n')
    
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Conversión de lenguaje natural a JSON\n')
    
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Integración con API para códigos IATA\n')
    
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Transformación de formatos de fecha\n')
    
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Manejo de múltiples formatos de entrada\n')
    
    func.add_run('✓').font.color.rgb = RGBColor(0, 128, 0)
    func.add_run(' Sistema de pruebas automatizado\n')
    
    # Guardar documento
    filename = 'Resultados_Bot_Asistente_Viajes.docx'
    doc.save(filename)
    print(f"\n✓ Documento Word creado exitosamente: {filename}")
    print(f"\nEl archivo contiene:")
    print(f"  • {len(mensajes_prueba)} casos de prueba con resultados")
    print(f"  • Especificaciones técnicas")
    print(f"  • Descripción de campos JSON")
    print(f"  • Tecnologías utilizadas")
    print(f"  • Funcionalidades implementadas")
    
    return filename


if __name__ == "__main__":
    print("=" * 80)
    print("GENERADOR DE REPORTE EN WORD")
    print("=" * 80)
    print("\nGenerando documento Word con los resultados del bot...")
    print("Por favor espera, esto puede tardar unos segundos...")
    
    try:
        archivo = crear_reporte_word()
        print(f"\n¡Listo! Abre el archivo '{archivo}' para ver los resultados.\n")
    except ImportError:
        print("\n✗ Error: Necesitas instalar python-docx")
        print("\nEjecuta: pip install python-docx")
        print("Luego vuelve a ejecutar este script.")
    except Exception as e:
        print(f"\n✗ Error al generar el documento: {str(e)}")
