import csv
from jinja2 import Template

TEMPLATE_PATH = 'templates/policy_template.rego'
CSV_PATH = 'sample_rules.csv'
OUT_DIR = 'policies_out'

def load_template():
    with open(TEMPLATE_PATH) as f:
        return Template(f.read())

def read_rules():
    with open(CSV_PATH) as f:
        return list(csv.DictReader(f))

def render_policy(rule, template):
    content = template.render(**rule)
    filename = f"{rule['name']}.rego"
    with open(f"{OUT_DIR}/{filename}", 'w') as out:
        out.write(content)
    print(f"Generated policy: {filename}")

if __name__ == '__main__':
    import os
    os.makedirs(OUT_DIR, exist_ok=True)
    tmpl = load_template()
    for rule in read_rules():
        # Convert numeric fields
        for key in ['start_hour','end_hour','min_trust']:
            rule[key] = int(rule[key])
        render_policy(rule, tmpl)