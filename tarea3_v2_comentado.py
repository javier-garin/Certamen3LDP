
# Librerias
import string
import os

# Funcion de busqueda de intercepcion de lineas entre palabras
# Recipe como entrada un lista de palabras que se desean interceptar y el mapa
# Retorna un set de lineas donde se interceptan
def intersect_rec(words, map):
    # Caso base: Si la lista de entrada esta vacia, retonar un set vacio
    if not words:
        return set()
    # Si la lista de entrada solo tiene 1 palabra, retonar el set de lineas donde aparece.
    if len(words) == 1:
        return set(map.get(words[0], []))

    # Aqui se hace la intercepcion
    # Se usan set porque permite usan operaciones semejantes a las de conjuntos
    # Usando "&" se puede retornar la intercepcion de elementos entre 2 sets
    # Entonces recursivemente va retornando los elementos que se interceptan
    # a medida que se va agotan de palabras/sets  que interceptar
    # Finalmente solo quedan los elementos/ids de lineas que lograr sobrevivir todas las intercepciones.
    return set(map.get(words[0], [])) & intersect_rec(words[1:], map)

# Stop words generadas por chatgpt
# Estas palabras seran removidas
stop_words = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and",
    "any", "are", "as", "at", "be", "because", "been", "before", "being", "below",
    "between", "both", "but", "by", "can", "could", "did", "do", "does", "doing",
    "down", "during", "each", "few", "for", "from", "further", "had", "has",
    "have", "having", "he", "her", "here", "hers", "herself", "him", "himself",
    "his", "how", "i", "if", "in", "into", "is", "it", "its", "itself", "just",
    "me", "more", "most", "my", "myself", "no", "nor", "not", "now", "of", "off",
    "on", "once", "only", "or", "other", "our", "ours", "ourselves", "out",
    "over", "own", "s", "same", "she", "should", "so", "some", "such", "t",
    "than", "that", "the", "their", "theirs", "them", "themselves", "then",
    "there", "these", "they", "this", "those", "through", "to", "too", "under",
    "until", "up", "very", "was", "we", "were", "what", "when", "where", "which",
    "while", "who", "whom", "why", "will", "with", "you", "your", "yours",
    "yourself", "yourselves"
} 

# Lista de palabras unicas hasta el momento vistas     
seen: set[str] = set()     

# Mapa de valores tales que: "Palabra" : [Lista de ids/ints de las lineas donde aparece la palabra]
key_map: dict[str, set[int]] = {}

# El siguiente bloque de codigo llena el mapa
# Por cada palabra unica que encuentra añade una entrada al mapa
# Cada entrada asocia una palabra con la lista de lineas donde aparece
os.makedirs("resultados", exist_ok=True)
with open("beeMovieScipt.txt", "r") as fin:
    for i, line in enumerate(fin, start=1):
        # Por cada linea del texto

        # 1. Remueve los simbolos de puntacion
        line = line.translate(str.maketrans("", "", string.punctuation))

        # 2. Remueve saltos de lineas u otros componentes a los extremos
        line = line.strip()

        # 3. Formatea todas las palabras a caracteres en minuscula
        line = line.lower()

        # 4. Fragmenta la lina en palabras individuales,
        #    remueve los caracteres numericos y los stopwords
        #    y las reune en una sola lista de palabras
        cleaned_words = [
            w for w in line.split()
            if w not in stop_words and not w.isdigit()
        ]

        # 5. Si encuentra una palabra no vista hasta el momento, añade un nuevo registro al mapa.
        #    Si ya se ha visto la palaba actualiza su registro en mapa (su lista de ints)
        for w in cleaned_words:
            if w not in seen:
                seen.add(w)
                key_map.setdefault(w, []).append(i)
            else:
                key_map[w].append(i)                  

        # Si se deseara crear docs por linea que contengan todos las palabras
        # Se puede usar el siguiente codigo
        # Solo para fines de simulacion, 
        # Preferimos no usarlo para no molestar al OS con 4500 archivos
       
       
       # 6. Reconstruye la linea
        #cleaned_line = " ".join(cleaned_words)

        # 7. Crea un nuevo archivo y la linea
        # filename = f"resultos/linea_{i}.txt"
        # with open(filename, "w") as fout:
            # fout.write(cleaned_line)

# Printea el mapa final con la palabras unicas en orden de aparicion
print("")
cnt = 0
reg_results = []
for key, value in key_map.items():
    cnt = cnt + 1
    result = str(cnt) + ". " + str(key) + " : " + str(value)
    print (result)
    reg_results.append(result)
    
print("")
print("Lista de palabras y ids de lineas donde aparecen en orden de aparicion.")
print("")
print("Se ha creado el directorio resultados, en el se genero el archivo indexacion.")
print("Se le han añadido numeros para contarlos.")

filename = f"resultados/indexacion.txt"
with open(filename, "w") as fout:
    for line in reg_results:
        fout.write(line + "\n")

# Por si se desean ver en orden alfabetico
# for word, values in sorted(key_map.items()):
    # print(word, values)

print("")
var = input("Ingrese palabras que desee interceptar: ")
var = var.strip()
var = var.lower()
target_words = [w for w in var.split()]
print("")

print ("Intercepciones en lineas: ", intersect_rec(target_words,key_map))

