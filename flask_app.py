import os
import json
import uuid
import requests
from flask import Flask, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename

# --- Configuração ---
DB_PATH = '/home/iejt/site_data.json'
TESTIMONIALS_PATH = '/home/iejt/testimonials.json'
STATIC_FOLDER_PATH = '/home/iejt/IEJT-Site'
UPLOAD_FOLDER = os.path.join(STATIC_FOLDER_PATH, 'uploads')
app = Flask(__name__)

# Garante que a pasta de uploads existe
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- Funções Auxiliares ---
def load_testimonials():
    """Carrega os depoimentos do arquivo separado"""
    if os.path.exists(TESTIMONIALS_PATH):
        with open(TESTIMONIALS_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_testimonials(testimonials):
    """Salva os depoimentos no arquivo separado"""
    with open(TESTIMONIALS_PATH, 'w', encoding='utf-8') as f:
        json.dump(testimonials, f, ensure_ascii=False, indent=4)

# --- Funções do Banco de Dados ---
def get_initial_data():
    """Retorna a estrutura de dados inicial completa e estável."""
    return {
        "siteContent": {
            "heroTitle": "Educação que transforma o futuro.",
            "heroSubtitle": "Do Maternal ao 9º Ano, um caminho de aprendizado, cuidado e desenvolvimento completo.",
            "heroImage": "https://images.unsplash.com/photo-1588075592446-265fd1e6e76f?q=80&w=2072&auto=format&fit=crop",
            "aboutTitle": "Sobre Nós: Uma Jornada de Cuidado e Conhecimento",
            "aboutText": "No Instituto de Educação João Teixeira - O Sapinho Feliz, acreditamos que cada criança é um universo de possibilidades.\n\nHá anos, nos dedicamos a criar um ambiente seguro, acolhedor e estimulante, onde o aprendizado vai além da sala de aula. Nossa missão é plantar as sementes do conhecimento e dos valores humanos, regando os sonhos de cada aluno para que floresçam em um futuro brilhante. Com uma equipe apaixonada e uma estrutura completa, somos mais que uma escola: somos uma família que cresce junto.",
            "aboutImage": "https://i.ibb.co/dw5Yry4H/upscalemedia-transformed.jpg",
            "historia": {
                "title": "Nossa História",
                "text": "Fundado há mais de uma década, o Instituto de Educação João Teixeira nasceu do sonho de transformar vidas através da educação. O que começou como uma pequena escola de bairro cresceu e se tornou referência em ensino de qualidade, mantendo sempre o carinho e a atenção individual que nos tornaram conhecidos como 'O Sapinho Feliz'.",
                "image": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?q=80&w=2022&auto=format&fit=crop"
            },
            "popup": {
                "enabled": False,
                "emoji": "🎉",
                "title": "Grande Novidade para 2026:",
                "text": "Agora somos parceiros do sistema de ensino <strong>Força Máxima</strong>!"
            },
            "nivelsEnsino": [
                {"title": "Educação Infantil", "subtitle": "(Maternal ao Pré-Escolar)", "image": "https://nosmulheresdaperiferia.com.br/wp-content/uploads/2022/10/Criancas-na-Creche-Vila-dos-Papeleiros-creche-municipal..jpg-1024x682.webp"},
                {"title": "Ensino Fundamental I", "subtitle": "(1º ao 5º Ano)", "image": "https://images.unsplash.com/photo-1588075592446-265fd1e6e76f?q=80&w=2072&auto=format&fit=crop"},
                {"title": "Ensino Fundamental II", "subtitle": "(6º ao 9º Ano)", "image": "https://images.unsplash.com/photo-1543269865-cbf427effbad?q=80&w=2070&auto=format&fit=crop"}
            ],
            "horarios": {
                "title": "Horários e Turnos",
                "subtitle": "Oferecemos flexibilidade para atender às necessidades de cada família",
                "turnos": [
                    {"id": 1, "nome": "Horário Parcial - Manhã", "horario": "7h30 às 12h", "turmas": "Maternal ao 9º Ano", "descricao": "Período ideal para crianças com atividades à tarde"},
                    {"id": 2, "nome": "Horário Parcial - Tarde", "horario": "13h às 17h30", "turmas": "Maternal ao 5º Ano", "descricao": "Perfeito para rotinas matinais em família"},
                    {"id": 3, "nome": "Horário Integral", "horario": "7h às 18h", "turmas": "Maternal ao 5º Ano", "descricao": "Inclui todas as refeições, atividades extras e acompanhamento completo"}
                ]
            },
            "faq": [
                {"id": 1, "pergunta": "Qual é a faixa etária atendida?", "resposta": "Atendemos crianças do Maternal (a partir de 2 anos) até o 9º ano do Ensino Fundamental."},
                {"id": 2, "pergunta": "O que está incluído na mensalidade?", "resposta": "A mensalidade inclui todas as atividades extracurriculares (judô, ballet, inglês, informática, capoeira), material didático básico, uso de todas as instalações e seguro escolar."},
                {"id": 3, "pergunta": "Como funcionam as refeições no horário integral?", "resposta": "No horário integral, oferecemos café da manhã, almoço, lanches da manhã e tarde. Todas as refeições são balanceadas e preparadas com acompanhamento nutricional."},
                {"id": 4, "pergunta": "Vocês oferecem transporte escolar?", "resposta": "Trabalhamos com parceiros de confiança que oferecem transporte escolar. Entre em contato para mais informações sobre as rotas disponíveis."},
                {"id": 5, "pergunta": "Como posso agendar uma visita?", "resposta": "Você pode agendar uma visita através do WhatsApp ou preenchendo o formulário de contato. Teremos prazer em mostrar nossa estrutura!"}
            ],
            "galeria": {
                "title": "Fotos, Espaços e Eventos",
                "subtitle": "Conheça nossa estrutura e momentos especiais",
                "googlePhotosUrl": "https://photos.app.goo.gl/vszVBhgYpyxN5e9a8",
                "descricao": "Veja nossos espaços, eventos e o dia a dia dos nossos alunos através das fotos.",
                "displayMode": "grid",
                "thumbnails": []
            },
            "localizacao": {
                "title": "Como nos encontrar?",
                "endereco": "Rua Ajuru, 110 - Vila Iguaçuana, Nova Iguaçu - RJ",
                "mapaEmbed": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3681.092146481127!2d-43.45366039999999!3d-22.6876134!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x99693a482d8281%3A0x18ca7d64af830409!2sIE.%20Jo%C3%A3o%20Teixeira%20-%20O%20Sapinho%20Feliz!5e0!3m2!1spt-BR!2sbr!4v1759723070976!5m2!1spt-BR!2sbr",
                "transportes": [
                    {"id": 1, "nome": "Transporte Escolar João", "whatsapp": "21987654321", "observacao": "Atende Vila Iguaçuana e adjacências"},
                    {"id": 2, "nome": "Transporte Escolar Maria", "whatsapp": "21976543210", "observacao": "Atende Centro e bairros próximos"}
                ],
                "transporteWhatsappMessage": "Olá, {nome}! Descobri seu contato através do site do Instituto João Teixeira - O Sapinho Feliz e gostaria de saber mais sobre o serviço de transporte escolar que você oferece."
            },
            "ctaHeader": {"type": "whatsapp", "text": "Matrículas Abertas", "whatsapp": "21993103365", "message": "Olá! Gostaria de saber mais sobre as matrículas.", "url": ""},
            "ctaHero": {"type": "whatsapp", "text": "Agende uma visita", "whatsapp": "21993103365", "message": "Olá! Gostaria de agendar uma visita.", "url": ""},
            "ctaFloat": {"type": "whatsapp", "text": "", "whatsapp": "21993103365", "message": "Olá! Gostaria de saber mais sobre a escola.", "url": "", "iconUrl": "https://images.icon-icons.com/2592/PNG/512/whatsapp_logo_icon_154480.png"},
            "footerDescription": "O futuro começa aqui! Educação de qualidade com foco no desenvolvimento completo do aluno.",
            "address": "Rua Ajuru, 110 - Vila Iguaçuana, Nova Iguaçu",
            "whatsapp": "21993103365",
            "instagram": "https://www.instagram.com/iejoaoteixeira/",
            "facebook": "https://www.facebook.com/colegiosapinhofeliz"
        },
        "diferenciais": [
            {"id": 1, "title": "Playground Completo", "icon": "fas fa-gamepad", "hoverGallery": ["https://i.ibb.co/gDFt25c/playground.jpg"], "details": {"title": "Diversão e Desenvolvimento", "description": "Nosso playground é um espaço seguro e estimulante, com piscina de bolinhas, escorregadores, fliperamas e muito mais para garantir a diversão e o desenvolvimento motor das crianças.", "professor": "Equipe de Recreação", "professorGender": "Masculino", "dias": "Diariamente", "horarios": "Durante o recreio", "valorExtra": "", "images": ["https://images.unsplash.com/photo-1608889476518-738c92f146a2?q=80&w=2070&auto=format&fit=crop"]}},
            {"id": 2, "title": "Aula de Inglês", "icon": "fas fa-language", "hoverGallery": ["https://i.ibb.co/vQ5B1sD/ingles.jpg"], "details": {"title": "Inglês para o Futuro", "description": "Aulas dinâmicas e interativas que preparam os alunos para um mundo globalizado, com foco em conversação e compreensão desde cedo.", "professor": "Ana", "professorGender": "Feminino", "dias": "Terças e Quintas", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 3, "title": "Aula de Informática", "icon": "fas fa-laptop-code", "hoverGallery": ["https://i.ibb.co/k3d2v2M/informatica.jpg"], "details": {"description": "Desenvolvimento do raciocínio lógico e da alfabetização digital, essenciais para o século XXI.", "professor": "Carlos", "professorGender": "Masculino", "dias": "Quartas", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 4, "title": "Aula de Ballet", "icon": "fas fa-person-dress", "hoverGallery": ["https://i.ibb.co/F8g3z8S/ballet.jpg"], "details": {"description": "Expressão corporal, disciplina e musicalidade através da dança clássica.", "professor": "", "professorGender": "Feminino", "dias": "Segundas e Sextas", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 5, "title": "Aula de Judô", "icon": "fas fa-user-ninja", "hoverGallery": ["https://i.ibb.co/Y0p0xM0/judo.jpg"], "details": {"description": "Arte marcial que ensina respeito, disciplina e autoconfiança.", "professor": "", "professorGender": "Masculino", "dias": "Terças e Quintas", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 6, "title": "Mini Fazendinha e Horta", "icon": "fas fa-seedling", "hoverGallery": ["https://i.ibb.co/q0wJy1N/horta.jpg"], "details": {"description": "Contato direto com a natureza, aprendendo sobre o ciclo da vida, cultivo de alimentos e respeito aos animais.", "professor": "", "professorGender": "Masculino", "dias": "Projetos Contínuos", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 7, "title": "Aula de Futebol", "icon": "fas fa-futbol", "hoverGallery": ["https://i.ibb.co/2K38s2S/futebol.jpg"], "details": {"description": "Trabalho em equipe, estratégia e muita diversão em nossa quadra.", "professor": "", "professorGender": "Masculino", "dias": "Quartas e Sextas", "horarios": "17:00 - 18:00", "valorExtra": "R$ 30,00", "images": []}},
            {"id": 8, "title": "Aula de Capoeira", "icon": "fas fa-person-running", "hoverGallery": ["https://i.ibb.co/g9sL1Gj/capoeira.jpg"], "details": {"description": "Expressão cultural brasileira que une esporte, música e história.", "professor": "", "professorGender": "Masculino", "dias": "Segundas", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 9, "title": "Reforço Escolar", "icon": "fas fa-chalkboard-teacher", "hoverGallery": ["https://i.ibb.co/CVCm9s3/reforco.jpg"], "details": {"description": "Acompanhamento individualizado para garantir que nenhum aluno fique para trás, tirando dúvidas e fortalecendo a base do conhecimento.", "professor": "", "professorGender": "Feminino", "dias": "Conforme a necessidade", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 10, "title": "Professora de AEE", "icon": "fas fa-puzzle-piece", "hoverGallery": ["https://i.ibb.co/yQ0N1Pb/aee.jpg"], "details": {"description": "Atendimento Educacional Especializado para apoiar o desenvolvimento de alunos com necessidades específicas, garantindo inclusão e igualdade.", "professor": "", "professorGender": "Feminino", "dias": "Atendimento Individual", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 11, "title": "Salas Climatizadas", "icon": "fas fa-snowflake", "hoverGallery": ["https://i.ibb.co/sKkL1Qh/climatizada.jpg"], "details": {"description": "Ambiente confortável e climatizado para garantir o bem-estar e a concentração dos alunos em todas as estações do ano.", "professor": "", "professorGender": "Masculino", "dias": "Sempre", "horarios": "", "valorExtra": "", "images": []}},
            {"id": 12, "title": "Novo Material Didático", "icon": "fas fa-book-open-reader", "hoverGallery": ["https://i.ibb.co/Y0W0xsc/material.jpg"], "details": {"title": "Parceria com Sistema Força Máxima", "description": "A partir de 2026, todo o nosso material didático será do Sistema de Ensino Força Máxima, preparando seu filho para grandes resultados e aprovações.", "professor": "", "professorGender": "Masculino", "dias": "A partir de 2026", "horarios": "", "valorExtra": "", "images": []}}
        ],
        "adminConfig": {
            "password": "admin"
        }
    }


def initialize_database():
    if not os.path.exists(DB_PATH):
        with open(DB_PATH, 'w', encoding='utf-8') as f:
            json.dump(get_initial_data(), f, ensure_ascii=False, indent=4)

def read_data_from_db():
    if not os.path.exists(DB_PATH):
        initialize_database()
    with open(DB_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Adiciona os testimonials do arquivo separado
    data['testimonials'] = load_testimonials()
    return data

def write_data_to_db(data):
    # Salva os testimonials separadamente
    if 'testimonials' in data:
        save_testimonials(data['testimonials'])
        # Remove do data principal antes de salvar
        data_to_save = {k: v for k, v in data.items() if k != 'testimonials'}
    else:
        data_to_save = data
    
    with open(DB_PATH, 'w', encoding='utf-8') as f:
        json.dump(data_to_save, f, ensure_ascii=False, indent=4)

# --- Endpoints da API ---
@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify(read_data_from_db())

@app.route('/api/data', methods=['POST'])
def save_data():
    if not request.json:
        return jsonify({"error": "Requisição inválida"}), 400
    write_data_to_db(request.json)
    return jsonify({"message": "Dados salvos com sucesso!"})

@app.route('/api/restore', methods=['POST'])
def restore_data():
    write_data_to_db(get_initial_data())
    return jsonify({"message": "Dados restaurados com sucesso!"})

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "Nenhum ficheiro enviado"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Nenhum ficheiro selecionado"}), 400
    if file:
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4().hex}_{filename}"
        file.save(os.path.join(UPLOAD_FOLDER, unique_filename))
        file_url = f'/uploads/{unique_filename}'
        return jsonify({"url": file_url})
    return jsonify({"error": "Tipo de ficheiro não permitido"}), 400

@app.route('/api/fetch-instagram-avatar', methods=['POST'])
def fetch_instagram_avatar():
    """Busca e salva a foto de perfil do Instagram"""
    try:
        data = request.get_json()
        username = data.get('username', '').strip().replace('@', '')
        
        if not username:
            return jsonify({"error": "Username não fornecido"}), 400
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'X-IG-App-ID': '936619743392459'
        }
        
        url = f'https://www.instagram.com/api/v1/users/web_profile_info/?username={username}'
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            
            foto_url = None
            if 'data' in result and 'user' in result['data']:
                user = result['data']['user']
                foto_url = user.get('profile_pic_url_hd') or user.get('profile_pic_url')
            
            if foto_url:
                img_response = requests.get(foto_url, timeout=10)
                if img_response.status_code == 200:
                    filename = f"avatar_{username}.jpg"
                    filepath = os.path.join(UPLOAD_FOLDER, filename)
                    
                    with open(filepath, 'wb') as f:
                        f.write(img_response.content)
                    
                    return jsonify({
                        "success": True,
                        "avatar_url": f'/uploads/{filename}',
                        "username": username
                    })
        
        return jsonify({"error": "Não foi possível buscar a foto"}), 404
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Rota para servir os arquivos estáticos ---
@app.route('/')
def serve_index():
    return send_from_directory(STATIC_FOLDER_PATH, 'index.html')

@app.route('/<path:filename>')
def serve_static_files(filename):
    return send_from_directory(STATIC_FOLDER_PATH, filename)

if __name__ == '__main__':
    initialize_database()
    app.run(debug=False)