# define regex patterns for various document fields
# each pattern is designed for Spanish-language PDF text extracted via pdfplumber
REGEX_PATTERNS = {
    # matches a valid email address (e.g. user@domain.com)
    "email": r'[\w\.-]+@[\w\.-]+\.\w+',
    # matches a 10-digit Mexican phone number (e.g. 7231234567)
    "telephone": r'\b\d{10}\b',
    # matches "Folio:" or "Folio" followed by digits (e.g. "Folio: 12345")
    "folio": r'Folio:?\s*(\d+)',
    # matches tax regime after "Régimen Fiscal:", captures "fisica" or "moral"
    "regimen_fiscal": r'Régimen\s+Fiscal:?.*?((?:fisica|moral))',
    # matches city name after "Ciudad:" (e.g. "Ciudad: La Paz")
    "city": r'Ciudad:?\s*([A-Za-zÁ-Úñ\s]+)',
    # matches state name after "Estado:" (e.g. "Estado: Baja California Sur")
    "state": r'Estado:?\s*([A-Za-zÁ-Úñ\s]+)',
    # matches numeric age after "Edad:" (e.g. "Edad: 30")
    "age": r'Edad:?\s*(\d+)',
    # matches first name after "Nombre:" — single word only (e.g. "Nombre: Aries")
    "name": r'Nombre:?\s*([A-Za-zÁ-Úñ]+)',
    # matches last name after "Apellidos:" — single word only
    "lastname": r'Apellidos:?\s*([A-Za-zÁ-Úñ]+)',
    # matches dealer/distributor number after "Distribuidor:" or "No. Distribuidor:" (e.g. "12345")
    "distributor_number": r'(?:No\.?\s*)?Distribuidor:?\s*(\d+)',
    # matches color name after "Color:" — single word (e.g. "Color: Azul")
    "color": r'Color:?\s*([A-Za-zÁ-Úñ]+)',
    # matches segment name after "Segmento:" — single word (e.g. "Segmento: Motos")
    "segment": r'Segmento:?\s*([A-Za-zÁ-Úñ]+)',
    # matches model group after "Grupo Modelo:" — first non-space token (e.g. "Grupo Modelo: Sports")
    "model_group": r'Grupo\s+Modelo:?\s*([^\s:]+)',
    # matches gender after "Género:" — single word (e.g. "Género: Masculino")
    "gender": r'Género:?\s*([A-Za-zÁ-Úñ]+)',
}
