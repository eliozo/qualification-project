import json
import re
from flask import Blueprint, render_template, request, session, url_for
from flask_babel import gettext
from markupsafe import escape
from eliozo.webmd_utils import fix_image_links, mathBeautify
from eliozo_dao.indexes_repository import (
    getSPARQLtopics,
    getSPARQLmethods,
    getSPARQLdomains,
    getSPARQLconcepts,
    getSPARQLconceptSolutions,
    getTopicDetails,
    getAllTopicChildren,
    getTopicProblemsSPARQL,
    getAllTopicsTableSPARQL
)

indexes_bp = Blueprint('indexes', __name__)

@indexes_bp.route('/topics', methods=['GET', 'POST'])
def getTopics():
    data = json.loads(getSPARQLtopics())

    all_topics = []
    all_topic_info = dict() # Vārdnīca visai prasmju tabulai

    current_topic = "NA"

    for item in data['results']['bindings']:
        # A new topic appears
        if item['topicIdentifier']['value'] != current_topic:
            all_topics.append(item['topicIdentifier']['value']) # Pievienojam jaunu prasmi sarakstam all_topics
            current_topic = item['topicIdentifier']['value'] # Atceramies pēdējo pievienoto vērtību, lai neiespraustu atkārtoti
            current_topic_info = dict() # Vārdnīca vienai tabulas rindai
            current_topic_info['topicIdentifier'] = current_topic
            current_topic_info['topicNumber'] = item['topicNumber']['value']
            number_items = item['topicNumber']['value'].split(".")

            beautiful_description = mathBeautify(item['topicDescription']['value'])
            current_topic_info['topicDescription'] = beautiful_description
            current_topic_info['topicName'] = mathBeautify(item['topicName']['value'])
            if "problemid" in item:
                current_topic_info['problems'] = [item['problemid']['value']]
            else:
                current_topic_info['problems'] = []
            all_topic_info[current_topic] = current_topic_info # Lielajā vārdnīcā iesprauž mazo vārdnīcu
        else:
            current_topic_info['problems'].append(item['problemid']['value']) # Pievieno tikai jauno uzdevuma ID

    # domain_titles = {'1': 'Algebra', '2': 'Kombinatorika', '3': 'Ģeometrija', '4': 'Skaitļu teorija'}
    structured_topics = []
    current_LTopics = None
    current_subtopics = None
    current_subsubtopics = None
    for topic in all_topics:
        topicNumber = all_topic_info[topic]['topicNumber']
        topicId = all_topic_info[topic]['topicIdentifier']

        if topicNumber.endswith('.0.0.0.0'):
            LTopics = []
            current_LTopics = LTopics
            L1_number = topicNumber[:-len('.0.0.0.0')]
            L1_name = all_topic_info[topic]['topicName']
            L1_desc = all_topic_info[topic]['topicDescription']
            L1_prob = all_topic_info[topic]['problems']
            structured_topics.append({'number':L1_number,
                                        'topicId':topicId,
                                        'name':L1_name,
                                        'desc':L1_desc,
                                        'prob':L1_prob,
                                        'subtopics': LTopics})
        elif topicNumber.endswith('.0.0.0'):
            subtopics = []
            current_subtopics = subtopics
            L2_number = topicNumber[:-len('.0.0.0')]
            L2_label = L2_number.replace('.', '_')
            L2_name = all_topic_info[topic]['topicName']
            L2_desc = all_topic_info[topic]['topicDescription']
            L2_prob = all_topic_info[topic]['problems']
            current_LTopics.append({'number':L2_number,
                                    'topicId':topicId,
                                    'label':L2_label,
                                    'name':L2_name,
                                    'desc':L2_desc,
                                    'prob': L2_prob,
                                    'subtopics': subtopics})
        elif topicNumber.endswith('.0.0'):
            subsubtopics = []
            current_subsubtopics = subsubtopics
            L3_number = topicNumber[:-len('.0.0')]
            L3_name = all_topic_info[topic]['topicName']
            L3_desc = all_topic_info[topic]['topicDescription']
            L3_prob = all_topic_info[topic]['problems']
            current_subtopics.append({'number':L3_number,
                                        'topicId':topicId,
                                        'name':L3_name,
                                        'desc': L3_desc,
                                        'prob': L3_prob,
                                        'subtopics':subsubtopics})
        else:
            L45_number = topicNumber
            if topicNumber.endswith('.0'):
                L45_number = topicNumber[:-len('.0')]
            L45_name = all_topic_info[topic]['topicName']
            L45_desc = all_topic_info[topic]['topicDescription']
            L45_prob = all_topic_info[topic]['problems']
            current_subsubtopics.append({'number':L45_number,
                                            'topicId':topicId,
                                            'name':L45_name, 
                                            'desc': L45_desc, 
                                            'prob':L45_prob})

    template_context = {
        'all_topics': all_topics,
        'all_topic_info': all_topic_info,
        'active': 'order_by',
        'navlinks': [
            {
                'url': 'indexes.getTopics', 
                'title': 'Topics'
            }
        ],
        'title': 'Tēmas',
        'structured_topics': structured_topics
    }

    return render_template('topics_content.html', **template_context)


@indexes_bp.route('/methods', methods=['GET', 'POST'])
def getMethods():
    lang = session.get('lang', 'lv')
    data = json.loads(getSPARQLmethods())

    all_methods = []
    all_methods_info = dict()

    current_method = "NA"

    for item in data['results']['bindings']:
        if item['methodID']['value'] != current_method:
            current_method = item['methodID']['value']
            all_methods.append(current_method)

            current_method_info = dict()

            current_method_info['identifier'] = item['methodID']['value'][4:]
            current_method_info['number'] = item['methodNumber']['value']
            current_method_info['name'] = item['methodName']['value']
            current_method_info['description'] = item['methodDescription']['value']

            if "problemid" in item:
                current_method_info['problems'] = [item['problemid']['value']]
            else:
                current_method_info['problems'] = []
            all_methods_info[current_method] = current_method_info
        else:
            current_method_info['problems'].append(item['problemid']['value'])    


    template_context = {
        'active': 'order_by',
        'all_methods': all_methods, 
        'all_methods_info': all_methods_info,
        'navlinks': [
            { 'url': 'indexes.getMethods', 'title': 'Methods' }
        ],
        'title': 'Metodes'
    }
    return render_template('methods_content.html', **template_context)


@indexes_bp.route('/genres', methods=['GET', 'POST'])
def getGenres():
    lang = session.get('lang', 'lv')
    data = json.loads(getSPARQLdomains())

    all_genres = {'1':[], '2':[], '3':[], '4':[]}
    all_genres_info = dict()

    current_genre = "NA"

    for item in data['results']['bindings']:
        if item['domainNumber']['value'].endswith('0.0'):
            pass

        elif item['domainID']['value'] != current_genre:
            current_genre = item['domainID']['value']
            current_domain = item['L1']['value']
            all_genres[current_domain].append(item['domainID']['value'])

            current_genre_info = dict()
            current_genre_info['domainIdentifier'] = item['domainID']['value'][4:]
            current_genre_info['domainNumber'] = item['domainNumber']['value']
            current_genre_info['domainName'] = item['domainName']['value']
            beautiful_description = mathBeautify(item['domainDescription']['value'])
            current_genre_info['domainDescription'] = beautiful_description
            if "problemid" in item:
                current_genre_info['problems'] = [item['problemid']['value']]
            else:
                current_genre_info['problems'] = []
            all_genres_info[current_genre] = current_genre_info # Lielajā vārdnīcā iesprauž mazo vārdnīcu
        else:
            current_genre_info['problems'].append(item['problemid']['value']) # Pievieno tikai jauno uzdevuma ID


    template_context = {
        'all_genres': all_genres,
        'domain_names': {'1':'Alg', '2':'Comb', '3':'Geom', '4':'NT'},
        'domain_keys': ['1', '2', '3', '4'],
        'all_genres_info': all_genres_info,
        'active': 'order_by',
        'navlinks': [
            {
                'url': 'indexes.getGenres', 
                'title': 'Genres'
            }
        ],
        'title': 'Žanri'
    }
    return render_template('genres_content.html', **template_context)    


# Letters in dictionary order; those missing from a language's own alphabet
# (such as Latvian Q, W, X, Y) stand where they do in the Latin alphabet.
ALPHABETS = {
    'en': 'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    'lv': 'AĀBCČDEĒFGĢHIĪJKĶLĻMNŅOPQRSŠTUŪVWXYZŽ',
    'lt': 'AĄBCČDEĘĖFGHIĮYJKLMNOPQRSŠTUŲŪVWXZŽ',
}


def alphabetKey(title, lang):
    """Sorting key by the alphabet of ``lang``; spaces and other signs precede letters."""
    alphabet = ALPHABETS.get(lang, ALPHABETS['en'])
    return [alphabet.find(char) for char in title.upper()]


def firstLetter(title):
    return next((char for char in title.upper() if char.isalpha()), '#')


def linkConcepts(html, concepts, group_page=''):
    """Replace concept IDs (TRM_DigitSum) in a description by links titled in the UI language.

    The links lead to the anchors of /concepts. ``group_page`` is the page that has the
    anchors of groups, if it is not the current one. Unknown IDs are left as they are.
    """
    def link(match):
        concept = concepts.get(match.group(0))
        if concept is None:
            return match.group(0)
        page = group_page if concept['isGroup'] else ''
        return '<a href="%s#%s">%s</a>' % (escape(page), concept['conceptID'], concept['term'])

    return re.sub(r'\bTRM_\w+', link, html)


@indexes_bp.route('/concepts', methods=['GET','POST'])
def getConcepts():
    """All concepts as an accordion: by group (default) or, with ?order=alphabet, by first letter.

    With ?solutions=1 the solutions that use a concept are listed after the problems
    that have it in the statement.
    """
    lang = session.get('lang', 'lv')
    concepts_problems = json.loads(getSPARQLconcepts())

    # concept -> solutions that use it (only on request)
    show_solutions = request.args.get('solutions') == '1'
    concept_solutions = {}
    if show_solutions:
        for item in json.loads(getSPARQLconceptSolutions())['results']['bindings']:
            concept_solutions.setdefault(item['concept']['value'], []).append({
                'problemid': item['problemID']['value'],
                'num': item['solutionNum']['value']
            })

    def text(item, name):
        # Plain text with LaTeX formulas; "<" in a formula must not become a tag
        return mathBeautify(str(escape(item[name]['value']))) if name in item else ''

    concept_list = []
    current_concept = "NA"
    current_problems = []
    for item in concepts_problems['results']['bindings']:
        concept = item['concept']['value']
        if concept != current_concept:
            current_concept = concept
            term_en = text(item, 'termEN')
            term = text(item, 'term' + lang.upper()) or term_en
            # current_problems is stored by reference, so problems of the same
            # concept found on later rows are picked up by the entry below.
            current_problems = []
            concept_list.append({
                'isGroup': item['L2']['value'] == '0',
                # Plain title without markup, for the alphabetical order
                'plainTerm': item.get('term' + lang.upper(), item['termEN'])['value'],
                'conceptID': item['conceptID']['value'],
                'term': term,
                # English term in parentheses; empty if it would repeat the title
                'termEN': term_en if term != term_en else '',
                'description': text(item, 'desc' + lang.upper()),
                'problems': current_problems,
                'solutions': concept_solutions.get(concept, [])
            })

        # Groups and unused concepts have no problems
        if 'problemID' in item:
            current_problems.append(item['problemID']['value'])

    order = 'alphabet' if request.args.get('order') == 'alphabet' else 'group'

    # The alphabetical list has no groups, so links to them lead to the list by group
    group_page = url_for('indexes.getConcepts', solutions=1 if show_solutions else None) if order == 'alphabet' else ''
    concepts_by_id = {concept['conceptID']: concept for concept in concept_list}
    for concept in concept_list:
        concept['description'] = linkConcepts(concept['description'], concepts_by_id, group_page)

    # Sections of the accordion; their ids are also the URL fragments that open them
    sections = []
    if order == 'alphabet':
        # Groups are only headings, so they are not listed among the concepts
        for concept in sorted((c for c in concept_list if not c['isGroup']),
                              key=lambda c: alphabetKey(c['plainTerm'], lang)):
            letter = firstLetter(concept['plainTerm'])
            if not sections or sections[-1]['id'] != letter:
                sections.append({'id': letter, 'term': letter, 'concepts': []})
            sections[-1]['concepts'].append(concept)
    else:
        # A group is followed by its concepts (the query sorts by L1, L2)
        for concept in concept_list:
            if concept['isGroup']:
                sections.append({'id': concept['conceptID'], 'term': concept['term'], 'termEN': concept['termEN'],
                                 'description': concept['description'], 'concepts': []})
            elif sections:
                sections[-1]['concepts'].append(concept)

    template_context = {
        'sections': sections,
        'order': order,
        'show_solutions': show_solutions,
        'active': 'order_by',
        'navlinks': [
            {
                'url': 'indexes.getConcepts', 
                'title': 'Concepts'
            }
        ],
        'title': gettext('Concepts')
    }
    return render_template('concepts_content.html', **template_context)

@indexes_bp.route('/topic_tasks', methods=['GET','POST']) # Kontrolieris, kas iegūst prasmes kopā ar uzdevumiem
def getTopic():
    topic = request.args.get('topicIdentifier')

    topic_details = json.loads(getTopicDetails(topic))
    parentNumber = topic_details['results']['bindings'][0]['topicNumber']['value']
    parentName = topic_details['results']['bindings'][0]['topicName']['value']
    parentDesc = topic_details['results']['bindings'][0]['topicDesc']['value']
    parentDesc = mathBeautify(parentDesc)

    all_topics = json.loads(getAllTopicChildren(topic))
    topic_list = []
    for topic_item in all_topics['results']['bindings']: # all_topics saraksts ar vārdnīcām
        prefLabel = topic_item['prefLabel']['value']
        topicName = topic_item['topicName']['value']
        topicName = mathBeautify(topicName)
        topicNum = topic_item['num']['value']
        dd = {'prefLabel': prefLabel, 'topicNum': topicNum, 'topicName': topicName}
        topic_list.append(dd)

    data = json.loads(getTopicProblemsSPARQL(topic))
    problem_list = []
    for data_item in data['results']['bindings']:
        problemTextHtml = data_item['text']['value']
        problemTextHtml = fix_image_links(problemTextHtml)
        problemTextHtml = mathBeautify(problemTextHtml)
        problem_list.append({'problemid': data_item['problemid']['value'], 'text': problemTextHtml})

    template_context = {
        'topic': topic,
        'parentNumber': parentNumber,
        'parentName': parentName,
        'parentDesc': parentDesc,
        'problem_list': problem_list,
        'topic_list' : topic_list,
        'active': 'order_by',
        'title': 'Tēma'
    }
    return render_template('topic_tasks_content.html', **template_context)


@indexes_bp.route('/topics_table', methods=['GET', 'POST'])
def getTopicsTable():
    x = getAllTopicsTableSPARQL()
    topics_json = json.loads(x)
    topics = []
    
    for item in topics_json['results']['bindings']:
        t_id = item['topicIdentifier']['value']
        t_name = item['topicName']['value']
        t_desc = item['topicDescription']['value']
        l1 = item['L1']['value']
        l2 = item['L2']['value']
        l3 = item['L3']['value']
        l4 = item['L4']['value']
        l5 = item['L5']['value']
        
        number = f"{l1}.{l2}.{l3}.{l4}.{l5}"
        topics.append({
            'number': number,
            'identifier': t_id,
            'name': mathBeautify(t_name),
            'description': mathBeautify(t_desc)
        })

    template_context = {
        'topics': topics,
        'active': 'order_by',
        'navlinks': [
            {'url':'indexes.getTopicsTable', 'title':'Topics Table'}
        ],
        'title': 'Topics List'
    }
    return render_template('topics_table.html', **template_context)
