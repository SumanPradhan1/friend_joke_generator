import streamlit as st 
st.set_page_config(page_title="COLLECTION CENTER 😂")
st.title("Maa Saraswati Sishu Mandir ⛩️")
name=st.text_input("Enter your name")
jokes={
    "subham":"Gedhu panda 🐼deunu be 💰,khaila bele khaidebu bhala se! ",
    "rajesh":"banuaa bhai kebe au deba💰 na magana khaiba bhabicha",
    "sunayana":"moti neiki katha bada bada 💰 paisa dela belaku kunthei!",
    "mamata":"goluni au kete 💸dele hebani 💸sabu kuade nebu looo... ",
    "sitanshu":"sita bhai au 💸 au kete houu!",
    "jagadisha":"jagula khali dj 🎛️ dele hebani💸 hele debaku padiba ",
    "suman":"jaha 💸 baliba suman bhai nku deba re....😉",
    "tiku":"paisa 💸 debaku padiba asa ki na asa",
    "asutosh":"padhi babu 💸 patha dhire na janila pari kn rahijaucha",
    "rahul":"10000, pari patha re pila bhalia bepara kaluni",
    "nilesh":"A pua deunu re kanjus hauchu je gangapur top dhani loka",
    "bandita":"Deunu lo jhia gangapur jaiki gua debi na kn 😅 ",
    "asish":"Dhika jibana ta sei jie abe jai 💸 dei nahi",
    "balaji":"kichi janunu nai 💸 patha re .....",
    "krupali":"gouduni dhire 💸 de bhabuchu dhire rahijibu nai....."
}
default_joke="Daya kari payment pathantu ,asa ki na asa !"
if st.button("Crack a Joke😂"):
    friend=name.strip().lower()
    if friend:
        joke=jokes.get(friend,default_joke)
        st.success(f"{name},{joke}")
    else:
        st.warning("please enter your name!")

