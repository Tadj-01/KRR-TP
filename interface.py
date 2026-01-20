import calculator as cl
import streamlit as st


calc = cl.calculator()

st.title("Calculator Application")

choice = st.pills("Pick Your Operation" , ["ADD" , "SUBTRACT" , "MULTIPLY" , "DIVIDE" , "SQRT" , "POWER" , "SIN" , "COS" , "TAN"])
if choice != None :    
     if choice in ["ADD" , "SUBTRACT" , "MULTIPLY" , "DIVIDE"] :
         x = st.number_input("Enter the first number : " , value = 0)
         y = st.number_input("Enter the second number : " , value = 0)
     elif choice in [ "SQRT" , "SIN" , "COS" , "TAN" ] :
         x = st.number_input("Enter the number : " , value = 0)
     else : 
         x = st.number_input("Enter the base number : " , value = 0)
         y = st.number_input("Enter expo number : " , value = 0)


if choice != None :    
 if st.button("Calculate") :
    if choice == "ADD" :
         st.code(f"Result -> { x } + { y } = { calc.add( x , y ) } " )
    elif choice == "SUBTRACT" :
         st.code(f"Result -> { x } - { y } = { calc.subtract( x , y ) } " )
    elif choice == "MULTIPLY" :
         st.code(f"Result -> { x } * { y } = { calc.multiply( x , y ) } " )
    elif choice == "DIVIDE" : 
         st.code(f"Result -> { x } / { y } = { calc.divide( x , y ) } " )
    elif choice == "POWER" :
         st.code(f"Result -> { x } ^ { y } = { calc.power( x , y ) } " )
    elif choice == "SQRT" : 
         st.code(f"Result -> SQRT ( { x } )  = { calc.sqrt( x ) } " )
    elif choice == "SIN" : 
         st.code(f"Result -> SIN ( { x } )  = { calc.sin( x ) } " )
    elif choice == "COS" : 
         st.code(f"Result -> COS ( { x } )  = { calc.cos( x ) } " )
    elif choice == "TAN" : 
         st.code(f"Result -> TAN ( { x } )  = { calc.tan( x ) } " )
    
 if st.button("Reset"):
    st.rerun()
   
 
         
    