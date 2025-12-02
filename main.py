#!/usr/bin/env python3
"""
BLIFT - Programa Principal
===========================
Programa interactivo para generar tablas de especificaciones técnicas.
"""

from blift_generator import BLIFTTableGenerator
from blift_data import ALL_TABLES
import sys

# Variable global para controlar generación multiidioma
multilingual_mode = False


def print_menu():
    """Muestra el menú principal."""
    global multilingual_mode

    print("\n" + "="*60)
    print("  BLIFT - Generador de Tablas de Especificaciones Técnicas")
    print("="*60)

    # Mostrar estado del modo multiidioma
    mode_status = "Activado (ES/EN/FR)" if multilingual_mode else "Desactivado (solo ES)"
    print(f"\n  Modo multiidioma: {mode_status}")

    print("\nTablas disponibles:")
    print()

    for idx, (key, table) in enumerate(ALL_TABLES.items(), 1):
        print(f"  {idx}. {table['name']}")

    print(f"  {len(ALL_TABLES) + 1}. Generar todas las tablas")
    print(f"  {len(ALL_TABLES) + 2}. Activar/Desactivar modo multiidioma")
    print(f"  0. Salir")
    print()


def generate_single_table(table_config, output_dir='./output'):
    """Genera una única tabla."""
    global multilingual_mode
    generator = BLIFTTableGenerator()

    output_path = f"{output_dir}/{table_config['filename']}"

    if multilingual_mode:
        # Generar en múltiples idiomas
        generator.create_multilingual_tables(
            headers=table_config['headers'],
            data=table_config['data'],
            output_path=output_path,
            col_widths=table_config.get('col_widths'),
            footer=table_config.get('footer')
        )
    else:
        # Generar solo en español
        generator.create_table(
            headers=table_config['headers'],
            data=table_config['data'],
            output_path=output_path,
            col_widths=table_config.get('col_widths'),
            footer=table_config.get('footer')
        )


def generate_all_tables(output_dir='./output'):
    """Genera todas las tablas disponibles."""
    global multilingual_mode
    generator = BLIFTTableGenerator()

    if multilingual_mode:
        print(f"\n🔄 Generando {len(ALL_TABLES)} tabla(s) en 3 idiomas (ES/EN/FR)...\n")
    else:
        print(f"\n🔄 Generando {len(ALL_TABLES)} tabla(s) en español...\n")

    for table_config in ALL_TABLES.values():
        output_path = f"{output_dir}/{table_config['filename']}"

        if multilingual_mode:
            # Generar en múltiples idiomas
            generator.create_multilingual_tables(
                headers=table_config['headers'],
                data=table_config['data'],
                output_path=output_path,
                col_widths=table_config.get('col_widths'),
                footer=table_config.get('footer')
            )
        else:
            # Generar solo en español
            generator.create_table(
                headers=table_config['headers'],
                data=table_config['data'],
                output_path=output_path,
                col_widths=table_config.get('col_widths'),
                footer=table_config.get('footer')
            )

    print(f"\n✅ Todas las tablas generadas en '{output_dir}/'")


def toggle_multilingual_mode():
    """Activa o desactiva el modo multiidioma."""
    global multilingual_mode
    multilingual_mode = not multilingual_mode
    status = "activado" if multilingual_mode else "desactivado"
    print(f"\n✅ Modo multiidioma {status}")
    if multilingual_mode:
        print("   Las tablas se generarán en Español, Inglés y Francés")
    else:
        print("   Las tablas se generarán solo en Español")


def main():
    """Función principal del programa."""
    output_dir = './output'

    while True:
        print_menu()

        try:
            choice = input("Selecciona una opción: ").strip()

            if choice == '0':
                print("\n👋 ¡Hasta luego!")
                sys.exit(0)

            choice_num = int(choice)

            if choice_num == len(ALL_TABLES) + 1:
                # Generar todas las tablas
                generate_all_tables(output_dir)

            elif choice_num == len(ALL_TABLES) + 2:
                # Activar/Desactivar modo multiidioma
                toggle_multilingual_mode()

            elif 1 <= choice_num <= len(ALL_TABLES):
                # Generar tabla específica
                table_key = list(ALL_TABLES.keys())[choice_num - 1]
                table_config = ALL_TABLES[table_key]
                print(f"\n🔄 Generando tabla: {table_config['name']}...")
                generate_single_table(table_config, output_dir)

            else:
                print("\n❌ Opción inválida. Por favor, selecciona un número del menú.")

        except ValueError:
            print("\n❌ Por favor, ingresa un número válido.")
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error: {e}")

        input("\nPresiona ENTER para continuar...")


if __name__ == "__main__":
    main()
