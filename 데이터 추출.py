import os
import pandas as pd

def extract_strawberry(df):
    before = len(df)
    #'딸기'인 행만 남기기
    filtered_df = df[df['품목']=='딸기']
    # 거르기 전/후 행 수 출력
    print(f'전체 {before:,}행 -> 딸기 {len(filtered_df):,}행')
    
    return filtered_df


folder_path = input('\n >> 경로명: ')
if folder_path.strip()[-1] != '\\':
    folder_path = folder_path + '\\'

for file_name in os.listdir(folder_path):
    if file_name.endswith('.xlsx'):
        file_path = os.path.join(folder_path, file_name)
        df = pd.read_excel(file_path)
        if 'env' in file_name:              # 환경 파일이면 딸기만 남기기
            df = extract_strawberry(df)           
        csv_file_name = file_name.replace('.xlsx', '.csv')
        csv_file_path = os.path.join(folder_path, csv_file_name)
        df.to_csv(csv_file_path, encoding='utf-8-sig', index=False)
        print('', file_path, '->', csv_file_path)

