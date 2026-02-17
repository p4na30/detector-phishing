import kagglehub
import pandas as pd
import os # Necesario para manejar las listas de archivos

def load_data():
    print("Descargando dataset desde Kaggle...")
    # código de descarga
    path = kagglehub.dataset_download("kaggleprollc/phishing-url-websites-dataset-phiusiil")
    print("Dataset descargado en:", path)
    # Buscar el archivo .csv dentro de esa carpeta
    archivos_en_carpeta = os.listdir(path)
    nombre_archivo_csv = [f for f in archivos_en_carpeta if f.endswith('.csv')][0]
    
    ruta_completa = os.path.join(path, nombre_archivo_csv)
    
    #Cargar con Pandas
    df = pd.read_csv(ruta_completa)
    
    print("Columnas encontradas:", df.columns)
    
    return df

if __name__ == "__main__":
    df = load_data()
    print(df.head())