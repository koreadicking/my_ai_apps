##### 기본 정보 불러오기 #####
import streamlit as st
import openai

##### 기능 구현 함수 #####
def askGpt(prompt, apikey):
    # OpenAI API 클라이언트를 초기화합니다.
    client = openai.OpenAI(api_key=apikey)
    # GPT 모델에 프롬프트를 보내어 응답을 요청합니다.
    response = client.responses.create(
        model="gpt-5.6-luna",   # 요약 작업은 최저가 모델로 충분
        input=prompt
    )
    # 응답에서 요약된 텍스트를 추출하여 반환합니다.
    return response.output_text

##### 메인 함수 #####
##### 메인 함수 #####
def main():
    st.set_page_config(page_title="요약 프로그램")
    if "OPENAI_API" not in st.session_state:
        st.session_state["OPENAI_API"] = ""

    with st.sidebar:
        open_apikey = st.text_input(
            label="OPENAI API 키",
            placeholder="강사가 공유한 키 입력 (GitHub 업로드 금지)",
            value="",
            type="password",
        )
        if open_apikey:
            st.session_state["OPENAI_API"] = open_apikey

    st.header("📃 요약 프로그램")
    st.markdown("---")
    text = st.text_area("요약 할 글을 입력하세요", height=200)

    if st.button("요약"):
        # TODO 2: 좋은 질문 4가지 원칙(구체성, 구조, 역할, 출력 형식)을 적용해
        #         아래 prompt를 내 업무에 맞게 개선해 보세요.
        prompt = f"""
        아래 글을 핵심만 뽑아 한국어 불릿 3줄로 요약해 주세요.
        글 내용:
        {text}
        """
        with st.spinner("요약 중..."):
            st.info(askGpt(prompt, st.session_state["OPENAI_API"]))

if __name__ == "__main__":
    main()
