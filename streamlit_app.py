# Import python packages
import streamlit as st
from snowflake.snowpark.functions import col

# Write directly to the app
st.title(f":cup_with_straw: Customize your Smoothie! :cup_with_straw:")
st.write(
  """Choose the fruits you want in your custom Smoothie!
  """
)

name_on_order = st.text_input('Name On Smoothie:')
st.write('The name on your Smoothie will be : ', name_on_order)


cnx = st.connection("snowflake")
session = cnx.session()


my_dataframe = session.table("smoothies.public.fruit_options").select(col('Fruit_Name'))
# st.dataframe(data=my_dataframe, use_container_width=True)

ing_list = st.multiselect(
    'Choose up to 5 ingredients: '
    , my_dataframe, max_selections=5)



if ing_list:
    # st.write(ingredients_list)
    ing_str = ''
    for fruit in ing_list:
        ing_str+= ''.join(fruit.split())
    st.write(ing_str)
    my_insert_stmt = """ INSERT INTO SMOOTHIES.PUBLIC.ORDERS (NAME_ON_ORDER, INGREDIENTS)
                    values ('""" + ing_str + """','"""+name_on_order+ """')"""


    time_to_insert = st.button('Submit Order')
    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        st.success('Your Smoothie is ordered!', icon="✅")



import requests  
smoothiefroot_response = requests.get("[https://my.smoothiefroot.com/api/fruit/watermelon](https://my.smoothiefroot.com/api/fruit/watermelon)")  
st.text(smoothiefroot_response)

