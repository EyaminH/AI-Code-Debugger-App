import streamlit as st
from PIL import Image
from w2m71_api_call import ans_generator 

st.title('AI Code Debugger App', anchor=False)

images = st.file_uploader('Upload the image of code (max 3 images)',
                 ('png', 'jpg','jpeg'),
                 accept_multiple_files=True
                 )
if images:
        if(len(images)>3):
            st.error("Upload at max 3 images")
        
        else:
            pil_images=[]
            for img in images:
                pil_img = Image.open(img)
                pil_images.append(pil_img)

            st.subheader("Uploaded images")
            col = st.columns(len(images))
            for i,per_image in enumerate(images):
                with col[i]:
                    st.image(per_image)
                    
                    
                    
option = st.selectbox('Select an option',
              ['Hints', 'Solution with code'],
              index=None
              )


button = st.button('Debug Code', type='primary')


if button:
    if not images:
        st.error('Upload at least 1 image')
    elif not option:
        st.error('Select one option')
        
    if images and option and len(images)<=3:
        
        with st.container(border=True):
            st.subheader(f'The {option} :', anchor=False)
            
            with st.spinner('AI is generating'):
                generater_ans = ans_generator(pil_images, option)
                st.markdown(generater_ans)