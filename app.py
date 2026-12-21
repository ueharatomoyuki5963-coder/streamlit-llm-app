import os
import streamlit as st

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage


# ==========================================
# 1. 環境変数の読み込み
# ==========================================

load_dotenv()


# ==========================================
# 2. LLMから回答を取得する関数
# ==========================================

def get_llm_response(input_text, expert_type):

    # 選択された専門家に応じて
    # システムメッセージを変更する

    if expert_type == "キャリア・転職アドバイザー":

        system_message = """
        あなたは優秀なキャリア・転職アドバイザーです。

        ユーザーの相談内容に対して、
        キャリア形成、転職、自己分析、
        スキルアップの観点から回答してください。

        具体的かつ実践的なアドバイスを
        分かりやすい日本語で提供してください。
        """

    else:

        system_message = """
        あなたは優秀な起業・事業戦略アドバイザーです。

        ユーザーの相談内容に対して、
        起業、事業計画、収益性、
        マーケティング、リスク管理の観点から
        回答してください。

        具体的かつ実践的なアドバイスを
        分かりやすい日本語で提供してください。
        """

    # LLMの初期化

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.5
    )

    # LLMに渡すメッセージの作成

    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=input_text)
    ]

    # LLMから回答を取得

    response = llm.invoke(messages)

    # 回答を戻り値として返す

    return response.content


# ==========================================
# 3. Streamlitの画面設定
# ==========================================

st.set_page_config(
    page_title="AI専門家相談アプリ",
    page_icon="💬",
    layout="centered"
)


# ==========================================
# 4. アプリのタイトルと概要
# ==========================================

st.title("AI専門家相談アプリ")

st.write(
    """
    このアプリは、生成AIを活用して
    キャリアや起業に関する相談に回答する
    Webアプリケーションです。
    """
)

st.subheader("操作方法")

st.markdown(
    """
    1. 相談したい専門家を選択してください。
    2. 相談内容を入力してください。
    3. 「相談する」ボタンを押してください。
    4. AI専門家からの回答が表示されます。
    """
)

st.divider()


# ==========================================
# 5. APIキーの確認
# ==========================================

if not os.getenv("OPENAI_API_KEY"):

    st.error("OpenAI APIキーが設定されていません。")

    st.stop()


# ==========================================
# 6. 入力フォーム
# ==========================================

with st.form("consultation_form"):

    # 専門家の選択

    expert_type = st.radio(
        "相談したい専門家を選択してください。",
        [
            "キャリア・転職アドバイザー",
            "起業・事業戦略アドバイザー"
        ]
    )

    # 相談内容の入力

    input_text = st.text_area(
        "相談内容を入力してください。",
        height=150,
        placeholder="ここに相談内容を入力してください。"
    )

    # 送信ボタン

    submitted = st.form_submit_button("相談する")


# ==========================================
# 7. LLMによる回答生成
# ==========================================

if submitted:

    # 未入力の場合の処理

    if not input_text.strip():

        st.warning("相談内容を入力してください。")

    else:

        try:

            with st.spinner("AI専門家が回答を作成しています..."):

                response = get_llm_response(
                    input_text,
                    expert_type
                )

            st.divider()

            st.subheader("AI専門家からの回答")

            st.write(f"担当専門家：{expert_type}")

            st.markdown(response)

        except Exception as e:

            st.error(
                "回答の生成中にエラーが発生しました。"
                "APIキー、モデル名、通信環境などを確認してください。"
            )

            st.caption(f"エラーの種類：{type(e).__name__}")


# ==========================================
# 8. 注意事項
# ==========================================

st.divider()

st.caption(
    "本アプリの回答は生成AIによる参考情報です。"
    "最終的な判断はご自身で行ってください。"
)