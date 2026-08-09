import streamlit as st

SAMPLE_MD = """# Sample Price List

## Beverages

- Coffee — $3.50 each
- Tea — $2.75 to $3.50
- Fresh juice — $4.25 (large)

## Snacks

- Croissant — $5.00$
- Muffin — $3.25$ / $6.50$ for 3-pack
- Cookie — buy at $3.00 get 2nd for $1.50$

## Meals

| Item | Price |
|------|------:|
| Sandwich | $8.95|
| Salad bowl | $9.50 |
| Soup of the day | $6.75 |

## Promo

Save $5 when you spend $50 or more. Catering from $100/day.

*Was $12.00$ — now $9.50*
"""


def replace_dollar_with_fullwidth(text):
    if not isinstance(text, str):
        return text
    return text.replace("$", "＄")


st.set_page_config(page_title="Price List", page_icon="🛒")
st.title("Sample Markdown Price List")

st.markdown(replace_dollar_with_fullwidth(SAMPLE_MD))

with st.expander("View raw markdown"):
    st.code(SAMPLE_MD, language="markdown")
