from flask import Flask, render_template, request, send_from_directory
import os
'''from dotenv import load_dotenv

load_dotenv()
'''
app = Flask(__name__)

app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY')
TOKEN_ADDRESS = os.getenv('TOKEN_ADDRESS')

DOCS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs')


TRANSLATIONS = {
    'en': {
        'nav_about': 'About',
        'nav_tokenomics': 'Tokenomics',
        'nav_roadmap': 'Roadmap',
        'nav_community': 'Community',
        'nav_docs': 'Docs',
        'btn_buy': 'Buy $AEON',
        'btn_litepaper': 'Litepaper',
        'btn_whitepaper': 'Whitepaper',
        'hero_tagline': 'Your Privacy. Your Power.',
        'hero_subtitle': 'Decentralized privacy ecosystem on Solana',
        'btn_learn': 'Learn More',
        'about_title': 'What is',
        'about_privacy_title': 'Privacy First',
        'about_privacy_desc': 'Your data belongs only to you. Complete transaction anonymity.',
        'about_fast_title': 'Lightning Fast',
        'about_fast_desc': 'Built on Solana — instant transactions, minimal fees.',
        'about_eco_title': 'Ecosystem',
        'about_eco_desc': 'Messenger, marketplace, payments — all protected by AEON.',
        'token_title': 'Tokenomics',
        'token_supply': 'Total Supply',
        'token_public': 'Public Sale',
        'token_marketing': 'Marketing & Airdrops',
        'token_liquidity': 'Liquidity Pool',
        'token_team': 'Team',
        'token_staking': 'Staking Rewards',
        'token_reserve': 'Reserve',
        'token_partners': 'Partners',
        'token_note': 'Note - Team and Reserve tokens are locked for 6–12 months with a gradual unlock.',
        'roadmap_title': 'Roadmap',
        'road_q1_25': 'Website, token, socials, community building',
        'road_q2_25': 'Token launch on Solana, DEX listings, liquidity',
        'road_q3_25': 'Staking platform, marketing campaign, partnerships',
        'road_q4_25': 'AEON Wallet beta, privacy features integration',
        'road_q1_26': 'CEX listings, mobile wallet, airdrops',
        'road_q2_26': 'Cross-chain bridge, expanded DeFi features',
        'road_q3_26': 'Privacy DEX, governance system, DAO launch',
        'road_q4_26': 'Full ecosystem: privacy tools, marketplace, payments',
        'community_title': 'Join the',
        'community_highlight': 'Movement',
        'community_text': 'Become part of the privacy revolution',
        'footer_slogan': 'Privacy is not a crime.'
    },
    'ru': {
        'nav_about': 'О проекте',
        'nav_tokenomics': 'Токеномика',
        'nav_roadmap': 'Дорожная карта',
        'nav_community': 'Сообщество',
        'nav_docs': 'Документы',
        'btn_buy': 'Купить $AEON',
        'btn_litepaper': 'Litepaper',
        'btn_whitepaper': 'Whitepaper',
        'hero_tagline': 'Твоя приватность. Твоя сила.',
        'hero_subtitle': 'Децентрализованная экосистема приватности на Solana',
        'btn_learn': 'Узнать больше',
        'about_title': 'Что такое',
        'about_privacy_title': 'Приватность прежде всего',
        'about_privacy_desc': 'Твои данные принадлежат только тебе. Полная анонимность транзакций.',
        'about_fast_title': 'Молниеносная скорость',
        'about_fast_desc': 'Построен на Solana — мгновенные транзакции, минимальные комиссии.',
        'about_eco_title': 'Экосистема',
        'about_eco_desc': 'Мессенджер, маркетплейс, платежи — всё под защитой AEON.',
        'token_title': 'Токеномика',
        'token_supply': 'Общее количество',
        'token_public': 'Публичная продажа',
        'token_marketing': 'Маркетинг и Аирдропы',
        'token_liquidity': 'Пул ликвидности',
        'token_team': 'Команда',
        'token_staking': 'Награды за стейкинг',
        'token_reserve': 'Резерв',
        'token_partners': 'Партнёры',
        'token_note': 'Примечание - токены Team и Reserve заморожены (Locked) на 6–12 месяцев с постепенным разморозом.',
        'roadmap_title': 'Дорожная карта',
        'road_q1_25': 'Сайт, токен, соцсети, создание комьюнити',
        'road_q2_25': 'Запуск токена на Solana, листинги DEX, ликвидность',
        'road_q3_25': 'Платформа стейкинга, маркетинг, партнёрства',
        'road_q4_25': 'AEON Wallet бета, интеграция privacy-функций',
        'road_q1_26': 'CEX листинги, мобильный кошелёк, аирдропы',
        'road_q2_26': 'Cross-chain мост, расширенные DeFi функции',
        'road_q3_26': 'Privacy DEX, система управления, запуск DAO',
        'road_q4_26': 'Полная экосистема: privacy-инструменты, маркетплейс, платежи',
        'community_title': 'Присоединяйся к',
        'community_highlight': 'Движению',
        'community_text': 'Стань частью революции приватности',
        'footer_slogan': 'Приватность — это не преступление.'
    },
    'zh': {
        'nav_about': '关于',
        'nav_tokenomics': '代币经济',
        'nav_roadmap': '路线图',
        'nav_community': '社区',
        'nav_docs': '文档',
        'btn_buy': '购买 $AEON',
        'btn_litepaper': 'Litepaper',
        'btn_whitepaper': 'Whitepaper',
        'hero_tagline': '你的隐私。你的力量。',
        'hero_subtitle': 'Solana上的去中心化隐私生态系统',
        'btn_learn': '了解更多',
        'about_title': '什么是',
        'about_privacy_title': '隐私优先',
        'about_privacy_desc': '您的数据只属于您。完全匿名交易。',
        'about_fast_title': '闪电般快速',
        'about_fast_desc': '基于Solana构建——即时交易，最低费用。',
        'about_eco_title': '生态系统',
        'about_eco_desc': '消息、市场、支付——全部由AEON保护。',
        'token_title': '代币经济',
        'token_supply': '总供应量',
        'token_public': '公开销售',
        'token_marketing': '营销和空投',
        'token_liquidity': '流动性池',
        'token_team': '团队',
        'token_staking': '质押奖励',
        'token_reserve': '储备',
        'token_partners': '合作伙伴',
        'token_note': '注意 - Team 和 Reserve 代币被锁定 6-12 个月，并逐步解锁。',
        'roadmap_title': '路线图',
        'road_q1_25': '网站、代币、社交媒体、社区建设',
        'road_q2_25': 'Solana代币发布、DEX上市、流动性',
        'road_q3_25': '质押平台、营销活动、合作伙伴',
        'road_q4_25': 'AEON钱包测试版、隐私功能集成',
        'road_q1_26': 'CEX上市、移动钱包、空投',
        'road_q2_26': '跨链桥、扩展DeFi功能',
        'road_q3_26': '隐私DEX、治理系统、DAO启动',
        'road_q4_26': '完整生态系统：隐私工具、市场、支付',
        'community_title': '加入',
        'community_highlight': '运动',
        'community_text': '成为隐私革命的一部分',
        'footer_slogan': '隐私不是犯罪。'
    },
    'ua': {
        'nav_about': 'Про проект',
        'nav_tokenomics': 'Токеноміка',
        'nav_roadmap': 'Дорожня карта',
        'nav_community': 'Спільнота',
        'nav_docs': 'Документи',
        'btn_buy': 'Купити $AEON',
        'btn_litepaper': 'Litepaper',
        'btn_whitepaper': 'Whitepaper',
        'hero_tagline': 'Твоя приватність. Твоя сила.',
        'hero_subtitle': 'Децентралізована екосистема приватності на Solana',
        'btn_learn': 'Дізнатись більше',
        'about_title': 'Що таке',
        'about_privacy_title': 'Приватність понад усе',
        'about_privacy_desc': 'Твої дані належать тільки тобі. Повна анонімність транзакцій.',
        'about_fast_title': 'Блискавична швидкість',
        'about_fast_desc': 'Побудований на Solana — миттєві транзакції, мінімальні комісії.',
        'about_eco_title': 'Екосистема',
        'about_eco_desc': 'Месенджер, маркетплейс, платежі — все під захистом AEON.',
        'token_title': 'Токеноміка',
        'token_supply': 'Загальна кількість',
        'token_public': 'Публічний продаж',
        'token_marketing': 'Маркетинг та Аірдропи',
        'token_liquidity': 'Пул ліквідності',
        'token_team': 'Команда',
        'token_staking': 'Нагороди за стейкінг',
        'token_reserve': 'Резерв',
        'token_partners': 'Партнери',
        'token_note': '*Примітка - токени Team та Reserve заморожені (Locked) на 6-12 місяців з поступовим розмороженням.',
        'roadmap_title': 'Дорожня карта',
        'road_q1_25': 'Сайт, токен, соцмережі, створення ком\'юніті',
        'road_q2_25': 'Запуск токена на Solana, лістинги DEX, ліквідність',
        'road_q3_25': 'Платформа стейкінгу, маркетинг, партнерства',
        'road_q4_25': 'AEON Wallet бета, інтеграція privacy-функцій',
        'road_q1_26': 'CEX лістинги, мобільний гаманець, аірдропи',
        'road_q2_26': 'Cross-chain міст, розширені DeFi функції',
        'road_q3_26': 'Privacy DEX, система управління, запуск DAO',
        'road_q4_26': 'Повна екосистема: privacy-інструменти, маркетплейс, платежі',
        'community_title': 'Приєднуйся до',
        'community_highlight': 'Руху',
        'community_text': 'Стань частиною революції приватності',
        'footer_slogan': 'Приватність — це не злочин.'
    }
}

@app.route('/')
@app.route('/<lang>')
def index(lang='en'):
    if lang not in TRANSLATIONS:
        lang = 'en'
    return render_template('index.html', t=TRANSLATIONS[lang], lang=lang)

@app.route('/docs/<path:filename>')
def serve_doc(filename):
    return send_from_directory(DOCS_DIR, filename)


if __name__ == '__main__':
    app.run(debug=True)
