#!/usr/bin/env python3
"""
BLIFT - Generador de Tablas de Especificaciones Técnicas
=========================================================
Módulo reutilizable para generar tablas con el estilo corporativo BLIFT.

Uso:
    from blift_generator import BLIFTTableGenerator

    generator = BLIFTTableGenerator()
    generator.create_table(
        headers=[("Columna 1", "unidad"), ("Columna 2", "unidad")],
        data=[["valor1", "valor2"], ["valor3", "valor4"]],
        output_path="mi_tabla.png"
    )
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from typing import List, Tuple, Optional, Dict, Any
from pathlib import Path


# Sistema de traducción para generación multiidioma
TRANSLATIONS = {
    'en': {
        # Headers comunes
        'Capacidad\nde\ncarga': 'Load\nCapacity',
        'Capacidad de carga': 'Load Capacity',
        'Ramales': 'Falls',
        'Velocidad\nde\nelevación': 'Lifting\nSpeed',
        'Velocidad de\nelevación': 'Lifting\nSpeed',
        'Velocidad \nde\nelevación': 'Lifting\nSpeed',
        'Potencia\nmotor\nelevación': 'Lifting\nMotor\nPower',
        'Altura': 'Height',
        'Grupo\nde\ntrabajo': 'Working\nGroup',
        'Grupo de\ntrabajo': 'Working\nGroup',
        'Apertura de\ncarro': 'Trolley\nOpening',
        'Potencia\nmotor\ntraslación': 'Travel\nMotor\nPower',
        'Luz de\ncarro': 'Trolley\nSpan',
        'Diámetro\nRueda': 'Wheel\nDiameter',
        'Luz entre\nRuedas': 'Wheelbase',
        'Carga': 'Load',

        # Footers
        'Polipasto de Cadena': 'Chain Hoist',
        'Polipasto Monorraíl 3.2T': 'Monorail Hoist 3.2T',
        'Polipasto Monorraíl 5T': 'Monorail Hoist 5T',
        'Polipasto Monorraíl 6.3T': 'Monorail Hoist 6.3T',
        'Polipasto Monorraíl 10T': 'Monorail Hoist 10T',
        'Polipasto Monorraíl 12.5T': 'Monorail Hoist 12.5T',
        'Polipasto Birraíl 3.2T': 'Double Rail Hoist 3.2T',
        'Polipasto Birraíl 5T': 'Double Rail Hoist 5T',
        'Polipasto Birraíl 6.3T': 'Double Rail Hoist 6.3T',
        'Polipasto Birraíl 10T': 'Double Rail Hoist 10T',
        'Polipasto Birraíl 12.5T': 'Double Rail Hoist 12.5T',
        'Testeros Monorraíl': 'Monorail End Carriages',
        'Testeros Birraíl': 'Double Rail End Carriages',
        'Testeros Bogies': 'Bogie End Carriages',
    },
    'fr': {
        # Headers comunes
        'Capacidad\nde\ncarga': 'Capacité\nde\nCharge',
        'Capacidad de carga': 'Capacité de Charge',
        'Ramales': 'Brins',
        'Velocidad\nde\nelevación': 'Vitesse\nde\nLevage',
        'Velocidad de\nelevación': 'Vitesse\nde\nLevage',
        'Velocidad \nde\nelevación': 'Vitesse\nde\nLevage',
        'Potencia\nmotor\nelevación': 'Puissance\nMoteur\nLevage',
        'Altura': 'Hauteur',
        'Grupo\nde\ntrabajo': 'Groupe\nde\nTravail',
        'Grupo de\ntrabajo': 'Groupe\nde\nTravail',
        'Apertura de\ncarro': 'Ouverture\ndu\nChariot',
        'Potencia\nmotor\ntraslación': 'Puissance\nMoteur\nTranslation',
        'Luz de\ncarro': 'Portée\ndu\nChariot',
        'Diámetro\nRueda': 'Diamètre\nRoue',
        'Luz entre\nRuedas': 'Empattement',
        'Carga': 'Charge',

        # Footers
        'Polipasto de Cadena': 'Palan à Chaîne',
        'Polipasto Monorraíl 3.2T': 'Palan Monorail 3.2T',
        'Polipasto Monorraíl 5T': 'Palan Monorail 5T',
        'Polipasto Monorraíl 6.3T': 'Palan Monorail 6.3T',
        'Polipasto Monorraíl 10T': 'Palan Monorail 10T',
        'Polipasto Monorraíl 12.5T': 'Palan Monorail 12.5T',
        'Polipasto Birraíl 3.2T': 'Palan Double Rail 3.2T',
        'Polipasto Birraíl 5T': 'Palan Double Rail 5T',
        'Polipasto Birraíl 6.3T': 'Palan Double Rail 6.3T',
        'Polipasto Birraíl 10T': 'Palan Double Rail 10T',
        'Polipasto Birraíl 12.5T': 'Palan Double Rail 12.5T',
        'Testeros Monorraíl': 'Chariots de Monorail',
        'Testeros Birraíl': 'Chariots Double Rail',
        'Testeros Bogies': 'Chariots Bogies',
    }
}


class BLIFTTableGenerator:
    """Generador de tablas con estilo corporativo BLIFT."""

    # Configuración de estilos por defecto
    DEFAULT_STYLE = {
        # Colores
        'header_bg': '#C5D92D',        # Verde lima característico
        'header_text': '#333333',      # Texto oscuro en header
        'row_even': '#FFFFFF',         # Filas pares - blanco
        'row_odd': '#F0F0F0',          # Filas impares - gris claro
        'text_color': '#555555',       # Color del texto de datos

        # Tipografía
        'font_family': 'DejaVu Sans',
        'header_font_size': 12,
        'unit_font_size': 10,
        'data_font_size': 11,

        # Dimensiones base
        'row_height': 0.45,
        'header_height': 0.6,
        'unit_row_height': 0.38,

        # DPI para exportación
        'dpi': 200,
    }

    def __init__(self, custom_style: Optional[Dict[str, Any]] = None):
        """
        Inicializa el generador.

        Args:
            custom_style: Diccionario con estilos personalizados que sobreescriben los defaults
        """
        self.style = self.DEFAULT_STYLE.copy()
        if custom_style:
            self.style.update(custom_style)

    def _translate(self, text: str, language: str) -> str:
        """
        Traduce un texto al idioma especificado.

        Args:
            text: Texto a traducir
            language: Código de idioma ('en', 'fr', 'es')

        Returns:
            Texto traducido o texto original si no hay traducción disponible
        """
        if language == 'es' or language not in TRANSLATIONS:
            return text
        return TRANSLATIONS[language].get(text, text)

    def _translate_headers(self, headers: List[Tuple[str, str]], language: str) -> List[Tuple[str, str]]:
        """
        Traduce los headers de la tabla al idioma especificado.

        Args:
            headers: Lista de tuplas (nombre_columna, unidad)
            language: Código de idioma ('en', 'fr', 'es')

        Returns:
            Lista de headers traducidos
        """
        if language == 'es':
            return headers

        translated = []
        for header_text, unit in headers:
            translated_header = self._translate(header_text, language)
            translated.append((translated_header, unit))
        return translated

    def _get_output_path_with_language(self, output_path: str, language: str) -> str:
        """
        Genera el nombre de archivo con sufijo de idioma.

        Args:
            output_path: Ruta original del archivo
            language: Código de idioma ('en', 'fr', 'es')

        Returns:
            Ruta del archivo con sufijo de idioma si no es español
        """
        if language == 'es':
            return output_path

        path_obj = Path(output_path)
        name_without_ext = path_obj.stem
        extension = path_obj.suffix
        parent = path_obj.parent

        new_filename = f"{name_without_ext}_{language}{extension}"
        return str(parent / new_filename)

    def _calculate_col_widths(self, headers: List[Tuple[str, str]], data: List[List[str]]) -> List[float]:
        """Calcula anchos de columna automáticamente basado en contenido."""
        num_cols = len(headers)
        widths = []

        for col_idx in range(num_cols):
            # Considerar header
            header_len = len(headers[col_idx][0].replace('\n', ''))
            unit_len = len(headers[col_idx][1])

            # Considerar datos
            max_data_len = max(len(str(row[col_idx])) for row in data) if data else 0

            # Calcular ancho (con mínimo) - Aumentado significativamente para evitar solapamiento
            max_len = max(header_len, unit_len, max_data_len)
            width = max(2.0, max_len * 0.22 + 0.8)  # Ancho aún mayor para garantizar separación
            widths.append(width)

        return widths

    def create_table(
        self,
        headers: List[Tuple[str, str]],
        data: List[List[str]],
        output_path: str,
        col_widths: Optional[List[float]] = None,
        footer: Optional[str] = None,
        language: str = 'es'
    ) -> str:
        """
        Genera una tabla con el estilo BLIFT.

        Args:
            headers: Lista de tuplas (nombre_columna, unidad)
            data: Lista de listas con los datos de cada fila
            output_path: Ruta donde guardar la imagen
            col_widths: Anchos de columna personalizados (opcional)
            footer: Texto del pie de página opcional
            language: Código de idioma ('es', 'en', 'fr'). Por defecto 'es'

        Returns:
            Ruta del archivo generado
        """
        # Traducir headers y footer si es necesario
        headers_translated = self._translate_headers(headers, language)
        footer_translated = self._translate(footer, language) if footer else None
        output_path_lang = self._get_output_path_with_language(output_path, language)

        # Calcular anchos si no se proporcionan (usar headers traducidos para cálculo correcto)
        if col_widths is None:
            col_widths = self._calculate_col_widths(headers_translated, data)

        # Calcular dimensiones totales
        num_rows = len(data)
        total_width = sum(col_widths)
        total_height = (
            self.style['header_height'] +
            self.style['unit_row_height'] +
            num_rows * self.style['row_height'] +
            0.1
        )

        if footer_translated:
            total_height += self.style['row_height']

        # Crear figura con dimensiones exactas de la tabla
        fig, ax = plt.subplots(figsize=(total_width, total_height))
        ax.set_xlim(0, total_width)
        ax.set_ylim(0, total_height)
        ax.set_aspect('equal')
        ax.axis('off')

        # Eliminar márgenes
        fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

        # Posición Y inicial
        y_pos = total_height - self.style['header_height']

        # Dibujar footer si existe (arriba de la tabla)
        if footer_translated:
            self._draw_footer(ax, footer_translated, col_widths, y_pos)
            y_pos -= self.style['row_height']

        # Dibujar header
        self._draw_header(ax, headers_translated, col_widths, y_pos)

        # Dibujar fila de unidades
        y_pos -= self.style['unit_row_height']
        self._draw_units(ax, headers_translated, col_widths, y_pos)

        # Dibujar datos
        for row_idx, row_data in enumerate(data):
            y_pos -= self.style['row_height']
            self._draw_data_row(ax, row_data, col_widths, y_pos, row_idx)

        # Guardar
        Path(output_path_lang).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(
            output_path_lang,
            dpi=self.style['dpi'],
            bbox_inches=None,
            facecolor='white',
            edgecolor='none'
        )
        plt.close()

        print(f"✅ Tabla generada: {output_path_lang}")
        return output_path_lang

    def create_multilingual_tables(
        self,
        headers: List[Tuple[str, str]],
        data: List[List[str]],
        output_path: str,
        col_widths: Optional[List[float]] = None,
        footer: Optional[str] = None,
        languages: List[str] = ['es', 'en', 'fr']
    ) -> List[str]:
        """
        Genera la misma tabla en múltiples idiomas.

        Args:
            headers: Lista de tuplas (nombre_columna, unidad)
            data: Lista de listas con los datos de cada fila
            output_path: Ruta base donde guardar las imágenes
            col_widths: Anchos de columna personalizados (opcional)
            footer: Texto del pie de página opcional
            languages: Lista de códigos de idioma. Por defecto ['es', 'en', 'fr']

        Returns:
            Lista de rutas de archivos generados
        """
        generated_files = []

        for lang in languages:
            file_path = self.create_table(
                headers=headers,
                data=data,
                output_path=output_path,
                col_widths=col_widths,
                footer=footer,
                language=lang
            )
            generated_files.append(file_path)

        return generated_files

    def _draw_header(self, ax, headers, col_widths, y_pos):
        """Dibuja la fila de encabezados."""
        x_pos = 0
        for i, (title, _) in enumerate(headers):
            col_width = col_widths[i]

            rect = patches.Rectangle(
                (x_pos, y_pos), col_width, self.style['header_height'],
                linewidth=0, facecolor=self.style['header_bg']
            )
            ax.add_patch(rect)

            ax.text(
                x_pos + col_width/2,
                y_pos + self.style['header_height']/2,
                title,
                ha='center', va='center',
                fontsize=self.style['header_font_size'],
                fontweight='bold',
                color=self.style['header_text'],
                fontfamily=self.style['font_family']
            )

            x_pos += col_width

    def _draw_units(self, ax, headers, col_widths, y_pos):
        """Dibuja la fila de unidades."""
        x_pos = 0
        for i, (_, unit) in enumerate(headers):
            col_width = col_widths[i]

            rect = patches.Rectangle(
                (x_pos, y_pos), col_width, self.style['unit_row_height'],
                linewidth=0, facecolor=self.style['header_bg']
            )
            ax.add_patch(rect)

            ax.text(
                x_pos + col_width/2,
                y_pos + self.style['unit_row_height']/2,
                unit,
                ha='center', va='center',
                fontsize=self.style['unit_font_size'],
                color=self.style['header_text'],
                fontfamily=self.style['font_family']
            )

            x_pos += col_width

    def _draw_data_row(self, ax, row_data, col_widths, y_pos, row_idx):
        """Dibuja una fila de datos."""
        x_pos = 0
        row_color = self.style['row_odd'] if row_idx % 2 == 0 else self.style['row_even']

        for col_idx, cell_value in enumerate(row_data):
            col_width = col_widths[col_idx]

            rect = patches.Rectangle(
                (x_pos, y_pos), col_width, self.style['row_height'],
                linewidth=0, facecolor=row_color
            )
            ax.add_patch(rect)

            ax.text(
                x_pos + col_width/2,
                y_pos + self.style['row_height']/2,
                str(cell_value),
                ha='center', va='center',
                fontsize=self.style['data_font_size'],
                color=self.style['text_color'],
                fontfamily=self.style['font_family']
            )

            x_pos += col_width

    def _draw_footer(self, ax, footer_text, col_widths, y_pos):
        """Dibuja el pie de página en la esquina superior izquierda."""
        footer_width = col_widths[0] * 2  # Ancho aproximado de 2 columnas

        # Posición X para alinear a la izquierda
        x_pos = 0

        # Dibujar rectángulo de fondo blanco
        rect = patches.Rectangle(
            (x_pos, y_pos),
            footer_width,
            self.style['row_height'],
            linewidth=0,
            facecolor=self.style['row_even']
        )
        ax.add_patch(rect)

        # Dibujar texto alineado a la izquierda
        ax.text(
            0.1,  # Pequeño margen desde el borde izquierdo
            y_pos + self.style['row_height'] / 2,
            footer_text,
            ha='left',
            va='center',
            fontsize=self.style['data_font_size'],
            color=self.style['text_color'],
            fontfamily=self.style['font_family'],
            fontstyle='italic'
        )
