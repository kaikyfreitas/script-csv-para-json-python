import csv
import json
import argparse
import logging
from pathlib import Path

# Configuração do logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def convert_csv_to_json(csv_path, json_path):
    """
    Lê um arquivo CSV e o converte para um arquivo JSON.
    """
    logging.info(f"Iniciando a conversão de '{csv_path}' para '{json_path}'...")

    try:
        # Lista para armazenar os dados lidos
        data = []

        # Abre o arquivo CSV para leitura
        with open(csv_path, mode='r', encoding='utf-8') as csv_file:
            # Usa DictReader para ler cada linha como um dicionário
            csv_reader = csv.DictReader(csv_file)

            # Converte os tipos de dados se possível (ex: strings para números)
            for row in csv_reader:
                processed_row = {}
                for key, value in row.items():
                    try:
                        # Tenta converter para inteiro, depois para float, senão mantém como string
                        processed_row[key] = int(value)
                    except ValueError:
                        try:
                            processed_row[key] = float(value)
                        except ValueError:
                            processed_row[key] = value
                data.append(processed_row)

        # Abre o arquivo JSON para escrita
        with open(json_path, mode='w', encoding='utf-8') as json_file:
            # Escreve a lista de dicionários no arquivo JSON
            # indent=4 formata o JSON para ser legível
            # ensure_ascii=False garante a codificação correta de caracteres acentuados
            json.dump(data, json_file, indent=4, ensure_ascii=False)

        logging.info(f"Conversão concluída com sucesso! {len(data)} linhas processadas.")

    except FileNotFoundError:
        logging.error(f"Erro: O arquivo de entrada '{csv_path}' não foi encontrado.")
    except Exception as e:
        logging.error(f"Ocorreu um erro inesperado durante a conversão: {e}")

def main():
    # Configuração dos argumentos de linha de comando
    parser = argparse.ArgumentParser(description="Converte um arquivo CSV para JSON.")
    parser.add_argument("csv_filepath", help="O caminho para o arquivo CSV de entrada.")
    parser.add_argument("--output", "-o", help="O caminho para o arquivo JSON de saída (opcional).")
    args = parser.parse_args()

    input_path = Path(args.csv_filepath)

    # Define o nome do arquivo de saída
    if args.output:
        output_path = Path(args.output)
    else:
        # Se não for especificado, cria um nome baseado no arquivo de entrada
        output_path = input_path.with_suffix('.json')

    convert_csv_to_json(input_path, output_path)

if __name__ == "__main__":
    main()