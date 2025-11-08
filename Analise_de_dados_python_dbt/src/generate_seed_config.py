# src/generate_seed_config.py

import pandas as pd
import yaml
import os

# --- Configurações do seu Projeto ---
PROJECT_NAME = 'analytics_transformations'
SEED_FILENAME = 'train.csv'
# O arquivo limpo está na pasta seeds/
SEED_PATH = os.path.join(
    'dbt_project', PROJECT_NAME, 'seeds', SEED_FILENAME
)

# O tipo de dado SQL seguro que queremos forçar na ingestão
SQL_SAFE_TYPE = 'text' # Usamos TEXT/VARCHAR para aceitar todos os dados (incluindo "NaN" e strings vazias)

def generate_yaml_config(csv_path, project_name, seed_name, sql_type):
    """
    Lê o CSV, extrai os nomes das colunas e gera o bloco YAML 
    para forçar a tipagem como 'text' no dbt seed.
    """
    try:
        # Lê apenas o cabeçalho do CSV para eficiência
        df = pd.read_csv(csv_path, nrows=1)
        
        column_types = {}
        for column_name in df.columns:
            # Garante que o nome da coluna esteja limpo para o YAML
            column_types[column_name] = sql_type

        # Estrutura de dados que será convertida para YAML
        yaml_data = {
            'seeds': {
                project_name: {
                    seed_name.replace('.csv', ''): {
                        '+column_types': column_types
                    }
                }
            }
        }
        
        # Converte o dicionário Python para a string YAML
        # O 'sort_keys=False' é para manter a ordem das colunas
        yaml_string = yaml.dump(yaml_data, indent=2, sort_keys=False)
        
        # O dump adiciona a linha 'seeds:' no topo, vamos remover isso e ajustar a formatação
        # para que possa ser colado DENTRO da seção 'seeds:' do dbt_project.yml
        
        # Esta parte é um pouco manual devido ao formato dbt_project.yml:
        lines = yaml_string.splitlines()
        
        # O resultado é complexo, vamos simplificar para o que o usuário vai colar:
        
        print("\n" + "="*50)
        print("✅ BLOCLO YAML PARA COLAR NO dbt_project.yml ✅")
        print("COLE ESTE BLOCO DENTRO DA SEÇÃO 'seeds:' existente:")
        print("="*50)
        
        # Itera sobre o dicionário para imprimir o bloco exato de +column_types
        print(f"  {project_name}:")
        print(f"    {seed_name.replace('.csv', '')}:")
        print(f"      +column_types:")
        for col, dtype in column_types.items():
             print(f"        {col}: \"{dtype}\"")
             
        print("="*50 + "\n")


    except FileNotFoundError:
        print(f"ERRO: Arquivo não encontrado no caminho: {csv_path}")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    # Execute o script com o nome do arquivo que foi gerado limpo
    generate_yaml_config(
        csv_path=os.path.join(
            'dbt_project', PROJECT_NAME, 'seeds', SEED_FILENAME
        ),
        project_name=PROJECT_NAME,
        seed_name=SEED_FILENAME,
        sql_type=SQL_SAFE_TYPE
    )