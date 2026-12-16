#!/usr/bin/env python3
"""Local spec and teacher-aid edits for the d9952a22 source revision."""

import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re


def read(path):
    return json.loads(path.read_text())


def clean(node, substitutions):
    if isinstance(node, dict):
        if node.get('cfu'):
            return
        for key, value in node.items():
            if key not in ('hero', 'build_log'):
                node[key] = replace(value, substitutions)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            node[i] = replace(value, substitutions)


def replace(value, substitutions):
    if isinstance(value, str):
        for form, replacement in substitutions:
            value = re.sub(form, replacement, value)
    else:
        clean(value, substitutions)
    return value


def source_lesson(source, number):
    return next(lesson for lesson in source['LESSONS'] if lesson['number'] == number)


def slide(spec, title):
    result, = [s for s in spec['slides'] if s['title'] == title]
    return result


def add(sl, section, content):
    sl['notes'].setdefault(section, []).append(content)


def rename(spec, aids, item, title):
    before = item['title']
    item['title'] = title
    for record in spec.get('figure_coverage', []) + aids['aids']:
        if record.get('slide') == before:
            record['slide'] = title


def plant_transport(n, s, a, src):
    if n == 6:
        add(s['slides'][17], 'say', 'Each stoma is a pore between two guard cells. In bright light the guard cells take in water, swell and open the pore.')
    if n == 7:
        clean(s, [('From Lesson 6, what opens the stomata at 2 pm on a hot Kibwezi afternoon\\? Give me the word\\.',
                   'From Lesson 6, what do the guard cells do in bright light? Give me the word.'),
                  ('At 2 pm in Kibwezi: stomata open →', 'At 2 pm in Kibwezi: stomata open in bright light →')])
        add(s['slides'][8], 'answer_key', 'The guard cells open the stomata in bright light.')
    if n == 10:
        clean(s, [('Partial stomatal closure limits loss', 'Guard cells lose turgor, so stomata partly close and limit water loss')])


def animal_nutrition(n, s, a, src):
    if n == 4:
        add(s['slides'][7], 'say', 'Seed-eaters such as weaver birds and finches have short, stout beaks. A stout seed-cracking beak is another kind of crushing beak.')
    if n == 6:
        s['slides'][0]['blocks'][0]['text'] = 'Recall hooked, crushing (including stout seed-cracking), long probing and filter beaks. Which will you see, where and why?'
        add(s['slides'][0], 'do', 'Recall the four types from Lessons 4 and 5: hooked, crushing including stout seed-cracking, long probing, and filter.')


def animal_respiration(n, s, a, src):
    if n != 12:
        return
    for document in (s, a):
        clean(document, [(r'(?i)lactic acid removal', 'breaking down the lactic acid'),
                         (r' and replenish ATP(?:/| and )CP stores', ''),
                         (r'help remove accumulated lactic acid and restore energy stores', 'help break down accumulated lactic acid'),
                         (r'helping restore energy stores such as phosphocreatine; some lactate is also used as fuel', 'helping break down accumulated lactic acid'),
                         (r' as the body restores ATP and phosphocreatine stores and uses some lactate as fuel', ' as the body breaks down accumulated lactic acid'),
                         (r' and to help restore ATP and creatine phosphate stores', ''),
                         (r'Use the term oxygen debt and explain how extra oxygen helps recovery', 'Use oxygen debt and explain the role of oxygen in breaking down the lactic acid')])
    target = next(item for item in s['slides'] if item['phase'] == 'explain' and 'Final Explanation' in item['title'])
    target['blocks'][1]['items'][-1] = 'Recovery: How does oxygen help break down the lactic acid?'
    add(target, 'do', 'In the recovery part of the written explanation, ask why breathing stays fast and how oxygen helps in breaking down the lactic acid.')


def atom(n, s, a, src):
    if n == 3:
        add(s['slides'][13], 'do', 'Use Part C as an extension: apply the 2, 8, 8 shell pattern only to the first 20 elements.')
        s['slides'][14]['subtitle'] = 'Part C extension: apply the third-shell pattern to the first 20 elements.'
    if n == 4:
        clean(s, [(r'Both atoms are chlorine\. One is heavier\. Would they give the same flame colour or different colours\? Write your prediction and reason\.',
                   'Thought experiment: the chlorine atoms have different masses. Would their electrons produce the same colour? Give a reason.'),
                  (r'In a flame test, we would predict ___ because ___\.', 'In the thought experiment, we predict ___ because ___.')])
        add(s['slides'][0], 'say', 'Chlorine does not give a characteristic colour in a school flame test. Treat this question as a thought experiment about the electrons.')


def salts(n, s, a, src):
    if n not in (6, 7, 8):
        return
    for doc in (s, a):
        clean(doc, [(r'CAN fertiliser is deliquescent', 'The ammonium nitrate in CAN fertiliser is deliquescent'),
                    (r'Deliquescent salts like CAN fertiliser', 'Deliquescent salts like the ammonium nitrate in CAN fertiliser')])
    field = source_lesson(src, n)['summaryTablePrompt']['learned']
    first = next((p for p in re.split(r'; |(?<=[.!?])\s+', field) if 'ammonium nitrate' in p), '')
    if first:
        add(s['summary'], 'do', 'Identify the deliquescent component as the ammonium nitrate in CAN fertiliser.')


def energy(n, s, a, src):
    if n == 7:
        s['summary']['next_lesson'] = 'Lesson 8: measure mechanical advantage and velocity ratio. We calculate efficiency in Lesson 10.'
    if n == 10:
        add(s['summary'], 'do', 'Recall that Lesson 8 measured MA and VR. Calculate efficiency here in Lesson 10.')


def climate(n, s, a, src):
    if n == 1:
        s['before_class'][2] = 'Prepare a qualitative strip that pairs the two dated Lewis Glacier images. Credit and date each image.'
        clean(s, [(r'whose estimates or reasons differ', 'who noticed different visible features'),
                  (r'Record their estimates', 'Record their observations'),
                  (r'If estimates differ widely, ask: Which date, area or assumption did you use\?',
                   'If accounts differ, ask: Which date and visible feature support your observation?')])
        clean(a, [(r'Teacher: Before copying, add comparable glacier areas, dates, units and a citation from a verified source\. If figures are unavailable, omit the table and use the statement alone\.',
                   'Teacher: Put the two dated, credited images beside this statement. Ask learners to describe visible change.')])
        aid = next(x for x in a['aids'] if 'Lewis Glacier' in x['title'])
        for section in aid['sections']:
            if section['table']:
                section['table'] = []
    if n == 3:
        add(s['summary'], 'do', 'Use the question-board notes to plan re-engagement in Lessons 4–6 of this six-lesson unit.')
    if n == 5:
        s['purpose'].append('Use Lesson 5, the last evidence-gathering lesson, to prepare for the synthesis in Lesson 6.')


def space(n, s, a, src):
    for doc in (s, a):
        clean(doc, [(r'from a single point 13\.8 billion years ago', '13.8 billion years ago in a very hot, dense state'),
                    (r'marked the origin of space, time, matter and energy', 'describes the early hot, dense state from which space expanded')])
    if n == 2:
        add(s['slides'][12], 'do', 'Use the near-uniform CMB in every direction as evidence for the same early hot, dense state. Space itself expanded.')


def electrostatics(n, s, a, src):
    if n == 6:
        add(s['slides'][15], 'answer_key', 'These two observations match a positive electroscope, as predicted by the induction steps. A decrease on its own does not establish the sign.')
    if n == 8:
        for doc in (s, a):
            clean(doc, [(r'What does a decrease in divergence show when the starting sign is known\?',
                         'Can a decrease in divergence prove the opposite sign? Why?'),
                        (r'a fall indicates the opposite sign', 'a fall only suggests the opposite sign because a neutral object can also make the leaf fall'),
                        (r'an initial fall means the opposite sign', 'an initial fall is only a hint of the opposite sign because a neutral object can also make the leaf fall')])
        add(s['slides'][11], 'say', 'A neutral object can also lower the divergence. Look for a rise to establish the same sign.')
    if n == len(src['LESSONS']):
        for sl in s['slides']:
            if sl.get('cfu'):
                continue
            sl['notes'] = replace(sl['notes'], [(r'a fall shows the opposite sign',
                                                'a fall is only a hint because a neutral object can also lower the divergence')])


def periodicity(n, s, a, src):
    for doc in (s, a):
        clean(doc, [(r'Why does sodium explode in Lake Victoria water\?', 'Why does sodium react violently with Lake Victoria water?'),
                    (r'Do not treat its separate pea-size ceiling as a target\.', 'Use that as the upper limit.'),
                    (r'(?<=medium, fast or )explosive', 'very violent')])
    if n == 1:
        clean(s, [(r'the flame was yellow-orange', 'any flame was yellow-orange')])
        add(s['safety'], 'do', 'For the approved teacher demonstration, the sodium piece must be no bigger than a grain of rice.')
        add(s['summary'], 'do', 'Describe the sodium as reacting violently. Record a yellow-orange flame only if it was seen.')
    if n in (2, 5, 15, 22, 25, 32, 33, 34):
        add(s['summary'], 'do', 'When referring to the Kisumu anchor, describe sodium as reacting violently with the water.')


def waves(n, s, a, src):
    substitutions = [
        (r'No echo heard', 'Very faint echo'),
        (r'No echo was heard', 'Only a very faint echo was heard'),
        (r'Why was there no clear echo on the open Nairobi grounds\?', 'Why was the echo on the open Nairobi grounds so faint?'),
        (r'Why is there no Nairobi echo\?', 'Why is the Nairobi echo so faint?'),
        (r'no audible echo', 'only a very faint echo'),
        (r'no (?:clear |separate )?echo was heard', 'only a very faint echo was heard'),
        (r'no echo on the Nairobi grounds', 'only a very faint echo on the Nairobi grounds'),
        (r'Why is there only a very faint echo on the Nairobi grounds\?', 'Why is the echo on the Nairobi grounds so faint?'),
        (r'heard no echo', 'heard only a very faint echo'),
        (r'and absent on the Nairobi grounds', 'and very faint on the Nairobi grounds'),
        (r'give no echo', 'give only a very faint echo'),
        (r'with no echo and compare', 'with a very faint echo and compare'),
        (r'no echo heard', 'very faint echo'),
        (r'Nairobi has no echo', 'the Nairobi echo is so faint'),
        (r'no echo was heard', 'only a very faint echo was heard'),
        (r'(?<=grounds \()no echo', 'very faint echo'),
        (r'(?<=Nairobi has )none', 'a very faint echo'),
        (r'no distinct return', 'a very faint return'),
        (r'Out only; \? for why only a very faint echo was heard', 'Out and faint return; ? for why it is so faint'),
        (r'One outward arrow, 300 m; \? for why only a very faint echo was heard',
         'Outward arrow and a faint return path; ask why the sound is so faint'),
        (r'The big wall is 300 m away and its calculated 1\.76 s delay is long enough for a separate return\. But the sound spreads, the grass and bushes reflect only about 10% and absorb about 90%, and the distant wall’s return is too faint to hear\.',
         'The wall is 300 m away, so the return travels 600 m. A 1.76 s delay is long enough to separate it, but the sound spreads over the open grounds and comes back very faint.'),
        (r'grass reflects only about 10% in our earlier comparison, so little returns from that surface; more energy can enter or be absorbed\. The open grounds also lack a strong nearby reflector\.',
         'The distant wall returns only a very faint sound after the sound has spread over the open grounds and travelled 600 m.'),
        (r' and absorption and scattering by grass and bushes\. The table.s about 10% reflected refers to grass, not the wall\.',
         '. The long return path and spreading make the echo hard to hear.'),
        (r'sound spreads over the open ground, grass absorbs sound, and the distant wall’s return is too faint to hear',
         'sound spreads over the open ground and travels 600 m in all, so the return is very faint'),
        (r'Add spreading arrows and label absorption and scattering by grass and bushes', 'Show the 600 m round trip and the sound spreading over the open grounds'),
        (r'spreading, absorption and scattering leave it too faint to hear', 'spreading over the open grounds and the long path make it very faint'),
        (r'the return is too faint because of spreading, absorption and scattering', 'the long path and spreading over the open grounds make the echo very faint'),
        (r' or been absorbed, so', ', so'),
    ]
    for doc in (s, a):
        clean(doc, substitutions)
    if n in (1, 2, 3, 4, 6, 7, 8, 10, 11, 12):
        add(s['summary'], 'do', 'Use the same anchor observation throughout: on the open Nairobi grounds near a wall 300 m away, the echo is very faint and hard to hear.')
    if n in (4, 8, 12):
        add(s['summary'], 'do', 'The Kisumu hall sounds muddy mainly because repeated reflections overlap in time (reverberation). Interference can also make some locations louder or quieter.')


def mechanical(n, s, a, src):
    if n not in (5, 6):
        return
    substitutions = [
        (r' \(784 N using 9\.8 N/kg\)', ''),
        (r'9\.8 N/kg|9\.8 m/s²', '10 N/kg'),
        (r'19,600', '20,000'),
        (r'2\.45 × 10⁻⁴', '2.5 × 10⁻⁴'),
        (r'245 mm²', '250 mm²'),
        (r'\b784\b', '800'),
        (r'0\.92235…', '0.94118…'),
        (r'0\.92 m', '0.94 m'),
        (r'1\.777…', '1.814…'),
        (r'3\.73 m', '3.81 m'),
        (r'362 J, or about 360 J|360 J \(362 J before rounding to tens\)|360 J|362 J', '376 J'),
        (r'2,744', '2,800'),
        (r'0\.22867…', '0.23333…'),
        (r'314 J', '327 J'),
        (r'12,740', '13,000'),
        (r'≈ 10\.0 m', '≈ 10.1 m'),
        (r'This matches 20 m − 10 m = 10 m\.', 'This is close to 20 m − 10 m = 10 m at the precision of the model.'),
    ]
    for doc in (s, a):
        clean(doc, substitutions)
    add(s['summary'], 'do', 'Use g = 10 N/kg consistently in the worked examples.')


def moments(n, s, a, src):
    if n == 2:
        for doc in (s, a):
            clean(doc, [(r'10–15 cm|10 to 15 cm', 'about 10 cm')])
        target = slide(s, 'Estimate the jerrycan’s moment')
        target['notes']['answer_key'] = ['Using 200 N and an estimated 0.10 m moment arm gives 20 N·m about the pivot leg. Accept 15–25 N·m for reasonable learner estimates.']
    if n != 6:
        return
    s['slides'][10]['blocks'][1]['text'] = 'Jerrycan: 20 kg, 0.10 m outside the pivot. Stool: 5 kg, 0.15 m inside. Use g = 10 N/kg.'
    s['slides'][10]['notes']['answer_key'][0] = ('A centred load is stable if its line of action stays inside the base after a small tilt. '
        'About the pivot leg, the jerrycan gives 200 N × 0.10 m = 20 N·m clockwise. '
        'The stool gives 50 N × 0.15 m = 7.5 N·m anticlockwise. The toppling moment is larger, so the stool topples.')
    target = s['slides'][13]
    for block in target['blocks']:
        if block['figure']:
            figure = json.loads(block['figure'])
            labels = {'0.15 m': '0.10 m', '0.10 m': '0.15 m', '0.1 m': '0.15 m', 'Stool: 30 N': 'Stool: 50 N'}
            for entry in figure['spec']['lines'] + figure['spec'].get('labels', []):
                if entry.get('label') in labels:
                    entry['label'] = labels[entry['label']]
                if entry.get('text') in labels:
                    entry['text'] = labels[entry['text']]
            block['figure'] = json.dumps(figure, ensure_ascii=False, separators=(',', ':'))
    replacements = [
        (r'Stool: 3 kg', 'Stool: 5 kg'),
        (r'0\.15 m beyond', '0.10 m beyond'),
        (r'0\.10 m on the other side', '0.15 m on the other side'),
        (r'The 30 N stool', 'The 50 N stool'),
        (r'200 N × 0\.15 m = 30 N·m', '200 N × 0.10 m = 20 N·m'),
        (r'30 N × 0\.1(?:0|5)? m = (?:4\.5|3) N·m', '50 N × 0.15 m = 7.5 N·m'),
        (r'30 N·m clockwise, 3 N·m anticlockwise', '20 N·m clockwise, 7.5 N·m anticlockwise'),
        (r'30 N·m (?:and|[>]) (?:4\.5|3) N·m', '20 N·m > 7.5 N·m'),
        (r'At a perpendicular distance of 0\.15 m, the jerrycan gives', 'At 0.10 m beyond the pivot, the jerrycan gives'),
    ]
    for doc in (target, a):
        clean(doc, replacements)


def plant_nutrition(n, s, a, src):
    if n == 4:
        add(s['slides'][10], 'answer_key', 'The sukuma wiki in shade makes less chlorophyll, so the leaves are paler. Reduced light also slows sugar production and growth.')
    if n in (5, 6, 8):
        add(s['summary'], 'do', 'Use the light-to-sugar chain to explain slow growth. Use the reduced chlorophyll from Lesson 4 to explain the paler colour.')
    if n == 7:
        s['goals'][0] = 'Explain why the dark stage runs in the daytime.'
        s['purpose'][2] = 'Distinguish slow growth from pallor. Use the chlorophyll explanation from Lesson 4 for pallor.'
        add(s['slides'][5], 'say', 'The dark stage runs in the daytime while the light stage supplies ATP and NADPH. At night the light stage stops, and the dark stage stops when those supplies run out.')
        add(s['slides'][5], 'answer_key', 'The dark stage does not use light directly. It runs in daylight using ATP and NADPH from the light stage.')
        add(s['summary'], 'do', 'Say explicitly that the dark stage runs in the daytime. The name describes its use of light, not the time of day.')
    if n == 10:
        plant_nutrition_capstone(s, a)


def plant_nutrition_capstone(s, a):
    s['purpose'] = ['Bring together the core lessons to explain midday wilting, overnight recovery and slow growth in shade.',
                    'Use the five stations and peer feedback to check evidence for the water route, the word equation, the starch test and the two stages.',
                    'Assess the three individual explanations using the core lessons. Label work from optional Lessons 3, 8 and 9 as extension.']
    s['before_class'][1:3] = [
        'Set out five A3 cards: the water pathway from Lesson 4, the Lesson 4 equations and inputs, the Lesson 5 starch evidence, the two-stage card, and the sukuma wiki and mushroom comparison from Lessons 1 and 2.',
        'If the starch photograph is unavailable, use class records. Place any optional leaf-section, rate-graph and mineral cards in a separate EXTENSION area.']
    s['glance']['rows'][2]['what'] = 'Record evidence at five stations; trace the water route.'
    s['glance']['big_ideas'] = [
        'Water loss through stomata can exceed supply through xylem. In shade, less light slows the supply from the light stage to the dark stage and reduces sugar for growth.']
    station = s['slides'][2]
    station['blocks'][0]['rows'][1][0] = '1. Water pathway'
    station['blocks'][0]['rows'][5][0] = '5. How organisms feed'
    station['notes']['do'][:2] = [
        'Set out the five core evidence cards. Keep material from optional Lessons 3, 8 and 9 separate and labelled EXTENSION.',
        'Use the water pathway and equation from Lesson 4, the Lesson 5 starch records, the two-stage card from Lessons 6–7, and the Lessons 1–2 nutrition comparison.']
    station['notes']['say'][1] = 'At Station 1: Where does water enter, how does it reach the leaf, and where does it leave on a hot midday?'
    station['notes']['say'][3] = 'At Station 5: What does sukuma wiki have that allows it to make food? How does the mushroom get food?'
    station['notes']['look_for'][1] = 'Look for water loss exceeding xylem supply at Station 1 and the distinction between an autotroph and a heterotroph at Station 5.'
    station['notes']['answer_key'][0] = 'Station 1: Roots take in water, xylem carries it to the leaves, and water vapour leaves through stomata. Wilting is possible when loss exceeds supply.'
    station['notes']['answer_key'][4] = 'Station 5: Sukuma wiki makes its own food by photosynthesis. A mushroom gets food from other material. The comparison does not measure water loss.'
    pathway = s['slides'][4]
    rename(s, a, pathway, 'Trace water through the plant')
    pathway['blocks'][0] = {
        'type': 'figure', 'style': 'caption', 'text': 'A drawing of the water pathway.',
        'items': [], 'rows': [], 'template': 'none', 'labels': [],
        'figure': json.dumps({'family': 'flow', 'spec': {'kind': 'flow',
            'nodes': [{'text': t} for t in ('Roots take in water', 'Xylem carries water to leaves',
                                            'Vapour leaves through stomata')],
            'per_row': 3}}, ensure_ascii=False)}
    pathway['notes'].update(do=['Use the route from Lesson 4 to check one station observation.'],
        say=['Trace water from the roots to the leaf and then to the air. What happens if loss is faster than supply?'],
        look_for=['Learners identify the xylem as the supply route and stomata as the route out.'],
        if_then=['If a learner traces water straight from the soil to the air, ask them to point to the two routes through the plant.'],
        why_this_works='The route links the visible wilt to the water entering and leaving the leaf.',
        answer_key=['Water enters at the roots, travels through xylem and leaves as vapour through stomata. Loss can outrun supply and lower turgor.'])
    model = s['slides'][5]
    model['blocks'][0]['items'] = ['leaf :: Sketch the water route and CO₂ entering stomata',
        'arrows_cycle :: Give the raw materials and word equation',
        'sun :: Cite the starch-test evidence',
        'seedling :: Link the light and dark stages and explain shade']
    model['notes']['do'][2:4] = [
        'Have groups draw a plant with water entering at the roots, moving up the xylem, and leaving through stomata. Add carbon dioxide entering through stomata.',
        'Check the word equation, starch evidence and two-stage link. Score: 1 = disconnected facts, 2 = one observation explained, 3 = both with evidence and the stage link, 4 = one coherent, accurate model. An EXTENSION box does not affect the mark.']
    model['notes']['say'][2:4] = [
        'Under the mango tree, what changes first? What does the light stage supply less of? What happens to sugar production and growth?',
        'Which starch-test result supports the claim that light and chlorophyll are needed?']
    model['notes']['look_for'] = ['Check the water route, the word equation, the starch evidence, the two locations in the chloroplast and the link between the stages.']
    model['notes']['if_then'][1] = 'If the starch evidence is missing, ask: Which result supports the need for light and chlorophyll?'
    model['notes']['answer_key'] = [
        'Water enters the roots and travels up xylem. It leaves through stomata as vapour. At hot midday, when loss exceeds supply, turgor falls and leaves droop. In the cooler night water loss slows.',
        'Carbon dioxide enters through stomata. Carbon dioxide and water make glucose and oxygen, using light absorbed by chlorophyll. The starch-test evidence shows that the green, lit parts make starch.',
        'The light stage takes place on the stacks of membranes. It supplies the dark stage in the fluid around them. Less light in shade slows this supply, so less sugar is made and growth slows. Less chlorophyll makes the leaves paler.']
    s['slides'][7]['notes']['answer_key'][0] = 'We added the xylem arrow to show water reaching the leaf. If water vapour leaves through stomata faster than xylem supplies water, turgor falls and the leaf droops.'
    add(s['slides'][8], 'do', 'Move questions that need optional Lessons 3, 8 or 9 to a separate EXTENSION column. Do not use them in the written task.')
    s['slides'][8]['notes']['answer_key'][1] = 'Example: The light stage supplies the dark stage. In shade it supplies less, so the dark stage makes less sugar.'
    s['slides'][9]['notes']['do'][1] = 'Choose one pair with a water-balance link and another with a link between light, sugar and growth.'
    s['slides'][9]['notes']['answer_key'] = model['notes']['answer_key']
    task = s['slides'][10]
    task['blocks'][0]['rows'][1][2] = 'stomata, transpiration, xylem, turgor'
    task['blocks'][0]['rows'][2][2] = 'chlorophyll, light stage, dark stage, glucose'
    add(task, 'do', 'Mark the core lessons only. Do not require or score leaf anatomy, limiting factors or minerals from the optional lessons.')
    task['notes']['answer_key'] = [
        'Part 1: In strong midday sun, water can leave through stomata by transpiration faster than xylem supplies it. Leaf cells lose turgor and the leaf wilts even in moist soil. At night, water loss slows and turgor can return.',
        'Part 2: Under the mango tree the plant gets less light. The light stage supplies less to the dark stage, so it makes less glucose for growth. With less chlorophyll, its leaves also look paler.',
        'Part 3: A Kiambu farmer can plant where there is enough sunlight and consider when to water. Water supply helps limit wilting and adequate light supports photosynthesis. A more reliable harvest helps households get enough vegetables.']
    summary = s['summary']
    summary['answer_observe'] = 'We compared the water route, word equation, starch-test results, two linked stages and how sukuma wiki and mushrooms obtain food.'
    summary['answer_learn'] = 'Water can leave through stomata faster than xylem supplies it, making leaves lose turgor and wilt. Less light slows the light stage, the dark stage makes less sugar, and growth slows. Less chlorophyll also makes leaves paler.'
    summary['answer_explain'] = task['notes']['answer_key'][2]
    summary['reflection'][3] = 'Did the responses explain both water loss and slower sugar production using the core lessons?'
    cards, stages, harvest = a['aids']
    cards['title'] = 'Gallery station cards: Plant Nutrition'
    cards['intro'] = 'Print each section as one station card. Use the separate two-stage card at Station 4. Label material from optional lessons EXTENSION.'
    cards['sections'][0]['heading'] = 'Station 1: Water pathway — Lesson 4'
    cards['sections'][0]['text'] = 'Trace water from roots through xylem to the leaf and out through stomata. When could water loss exceed the supply?'
    cards['sections'][3]['heading'] = 'Station 5: How organisms feed — Lessons 1–2'
    cards['sections'][3]['text'] = 'Compare sukuma wiki, which makes its own food, with a mushroom, which gets food from other material. What lets sukuma wiki make food?'
    harvest['sections'][0]['table'] = deepcopy(station['blocks'][0]['rows'])
    harvest['answers'] = list(station['notes']['answer_key'])


EXTRA_EDITS = {
    ('Biology', 'Plant_Nutrition'): plant_nutrition,
    ('Chemistry', 'Periodicity'): periodicity,
    ('Physics', 'Properties_of_Waves'): waves,
    ('Physics', 'Mechanical_Properties_of_Materials'): mechanical,
    ('Physics', 'Moments_of_Equilibrium'): moments,
}


def diffs(before, after, prefix=''):
    if before == after:
        return
    if isinstance(before, dict) and isinstance(after, dict):
        for key in dict.fromkeys([*before, *after]):
            yield from diffs(before.get(key), after.get(key), f'{prefix}/{key}')
    elif isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        for i, (a, b) in enumerate(zip(before, after)):
            yield from diffs(a, b, f'{prefix}/{i}')
    else:
        yield {'field': prefix, 'before': before, 'after': after}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--baseline', type=Path, required=True)
    ap.add_argument('--specs', type=Path, required=True)
    ap.add_argument('--p1-root', type=Path, required=True)
    ap.add_argument('--receipt', type=Path, required=True)
    args = ap.parse_args()
    edits = {
        ('Biology', 'Plant_Transport'): plant_transport,
        ('Biology', 'Animal_Nutrition'): animal_nutrition,
        ('Biology', 'Animal_Gaseous_Exchange_and_Respiration'): animal_respiration,
        ('Chemistry', 'The_Atom'): atom,
        ('Chemistry', 'Introduction_to_Salts'): salts,
        ('Physics', 'Energy,_Work,_Power_and_Machines'): energy,
        ('Physics', 'Greenhouse_Effect_and_Climate_Change'): climate,
        ('Physics', 'Introduction_to_Space_Physics'): space,
        ('Physics', 'Electrostatics'): electrostatics,
    }
    edits.update(EXTRA_EDITS)
    counts = Counter()
    with args.receipt.open('w') as out:
        for (subject, name), edit in edits.items():
            unit, = (args.baseline / subject).glob(f'*_{name}')
            source, = (args.p1_root / 'data/outputs/v2' / subject.replace(' ', '_') / unit.name).glob('*_data.json')
            data = read(source)
            for spec in sorted(unit.glob('L*.spec.json')):
                number = int(spec.name.split('.')[0][1:])
                aid = spec.with_name(f'L{number}.aids.json')
                previous, previous_aids = read(spec), read(aid)
                content, teacher_aids = deepcopy(previous), deepcopy(previous_aids)
                edit(number, content, teacher_aids, data)
                delta = list(diffs(previous, content)) + list(diffs(previous_aids, teacher_aids, '/aids'))
                if not delta:
                    continue
                assert [item for item in previous['slides'] if item.get('cfu')] == [item for item in content['slides'] if item.get('cfu')]
                for path, new in ((spec, content), (aid, teacher_aids)):
                    target = args.specs / path.relative_to(args.baseline)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text(json.dumps(new, indent=1, ensure_ascii=False) + '\n')
                counts[f'{subject}/{unit.name}'] += 1
                out.write(json.dumps({'unit': f'{subject}/{unit.name}', 'lesson': number,
                                      'lessonId': content['lessonId'], 'changes': delta}, ensure_ascii=False) + '\n')
                out.flush()
    print(json.dumps(dict(counts), indent=2))


if __name__ == '__main__':
    main()
