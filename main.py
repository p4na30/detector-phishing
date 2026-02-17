import kagglehub
import pandas as pd
import os
import re
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

def get_url_length(url):
    """Devuelve la longitud de la URL."""
    return len(url)

def count_dots(url):
    """Cuenta cuántos puntos '.' tiene la URL."""
    return url.count('.')

def has_ip_address(url):
    """Devuelve 1 si la URL tiene una IP, 0 si no."""
    # BuscaMOS un patrón de 4 números separados por puntos.
    patron_ip = r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
    # Usa re.search(patron, string) para buscar el patrón dentro de la URL.
    match = re.search(patron_ip, url)
    if match:
        return 1
    else:
        return 0

def extract_features(url):
    """Convierte una URL texto en números para el modelo."""
    return [
        get_url_length(url),
        count_dots(url),
        has_ip_address(url),
        1 if "@" in url else 0 
    ]

# --- ZONA DE CARGA Y ENTRENAMIENTO ---

def load_and_train():
    print("Verificando dataset...")
    path = kagglehub.dataset_download("kaggleprollc/phishing-url-websites-dataset-phiusiil")
    csv_files = [f for f in os.listdir(path) if f.endswith('.csv')]
    if not csv_files:
        print("Error: No se encontró CSV.")
        return None
    
    df = pd.read_csv(os.path.join(path, csv_files[0]))
    print(f"Dataset cargado: {len(df)} URLs para entrenar.")

    # Preparación de los datos
    # X = Las características calculables de cada URL
    # y = La etiqueta (1 para legítimo, 0 para phishing)
    print("Extrayendo características (esto toma unos segundos)...")
    X = [extract_features(url) for url in df['URL']]
    y = df['label'] # 1 = Legítimo, 0 = Phishing

    # Entrenamiento de modelo
    print("Entrenando modelo artificial (RandomForestClassifier)...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=50) # 50 árboles de decisión
    model.fit(X_train, y_train)
    
    acc = model.score(X_test, y_test)
    print(f"🚀 ¡Listo! Precisión del modelo: {acc*100:.2f}%")
    
    return model

# --- (CLI) ---

def main():
    model = load_and_train()
    
    print("\n" + "="*40)
    print("   DETECTOR DE PHISHING - DESARROLLADO POR DIEGO BARBA")
    print("="*40)
    print("Escriba una URL para analizar (ej: google.com)")
    print("Escriba 'salir' para terminar.\n")

    while True:
        user_input = input(">> URL: ").strip()
        if user_input.lower() == 'salir':
            break
        if not user_input: continue
        #Convertimos la URL del usuario a números con las funciones
        features = [extract_features(user_input)]
        #Predicción
        pred = model.predict(features)[0]
        prob = model.predict_proba(features)[0]
        # Interpretación
        resultado = "LEGÍTIMA PUEDES ACCEDER A ESTA URL SIN MIEDO" if pred == 1 else "PHISHING DETECTADO POR FAVOR DE NO INGRESAR A ESTA URL"
        desconfianza = prob[pred] * 100
        """printeado"""
        print(f"Resultado: {resultado}")
        print(f"Porcentaje de desconfianza: {desconfianza:.1f}%")
        print("-" * 20)

if __name__ == "__main__":
    main()