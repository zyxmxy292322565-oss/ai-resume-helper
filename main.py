import streamlit as st

from chains import (
    generate_keywords,
    analyze_resume_gap,
    rewrite_project_experience,
    generate_interview_questions
)

# -------------------
# Streamlit 页面
# -------------------
st.title("LangChain 简历优化 Demo")

# -------------------
# 侧边栏：使用说明和辅助功能
# -------------------
st.sidebar.title("使用说明")

st.sidebar.markdown("""
这个工具可以帮助你根据目标岗位优化简历。

使用步骤：
1. 输入或上传简历
2. 输入目标岗位
3. 点击生成优化简历
4. 查看岗位关键词、简历分析、优化简历和面试问题
""")

example_job = st.sidebar.selectbox(
    "选择一个示例岗位",
    [
        "大模型应用开发工程师",
        "AI 应用工程师",
        "Python 后端开发工程师",
        "数据分析师"
    ]
)

sample_resume = """
姓名：张三

求职方向：AI 应用开发工程师

技能：
- 熟悉 Python 基础语法
- 使用过 Streamlit 搭建网页应用
- 使用过 LangChain 调用大模型
- 了解 PromptTemplate 和 Chain 的基本用法
- 能够使用 API Key 调用大模型接口

项目经历：
1. AI 简历优化助手
使用 Streamlit 搭建前端页面，用户可以输入简历和目标岗位。
使用 LangChain 封装大模型调用流程，实现岗位关键词提取、简历分析、简历改写和面试问题生成。
通过 PromptTemplate 设计不同任务的提示词模板，提高输出结果的结构化程度。

2. 简单问答机器人
使用 Python 调用大模型 API，实现用户输入问题后返回回答。
"""

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if st.sidebar.button("填入示例简历"):
    st.session_state.resume_text = sample_resume

if st.sidebar.button("清空生成结果"):
    st.session_state.keywords = ""
    st.session_state.gap = ""
    st.session_state.rewritten = ""
    st.session_state.questions = ""
    st.success("结果已清空")

# -------------------
# 初始化 session_state，用来保存 AI 生成结果
# -------------------
if "keywords" not in st.session_state:
    st.session_state.keywords = ""

if "gap" not in st.session_state:
    st.session_state.gap = ""

if "rewritten" not in st.session_state:
    st.session_state.rewritten = ""

if "questions" not in st.session_state:
    st.session_state.questions = ""

# -------------------
# 输入表单
# -------------------
with st.form("resume_form"):
    resume_text = st.text_area(
        "请输入简历内容",
        value=st.session_state.resume_text,
        height=200
    )

    uploaded_file = st.file_uploader(
        "请上传简历 txt 文件",
        type=["txt"]
    )

    target_job = st.text_input(
        "请输入目标岗位",
        value=example_job
    )

    submitted = st.form_submit_button("生成优化简历")

if uploaded_file is not None:
    resume_text = uploaded_file.read().decode("utf-8")

if submitted:
    if not resume_text or not target_job:
        st.warning("请输入简历内容和目标岗位")
    else:
        try:
            with st.spinner("AI 正在分析岗位关键词..."):
                st.session_state.keywords = generate_keywords(target_job)

            with st.spinner("AI 正在分析简历..."):
                st.session_state.gap = analyze_resume_gap(
                    resume_text,
                    target_job,
                    st.session_state.keywords
                )

            with st.spinner("AI 正在改写简历..."):
                st.session_state.rewritten = rewrite_project_experience(
                    resume_text,
                    target_job,
                    st.session_state.gap
                )

            with st.spinner("AI 正在生成面试问题..."):
                st.session_state.questions = generate_interview_questions(
                    st.session_state.rewritten,
                    target_job
                )

            st.success("生成完成，结果已保存")

        except Exception as e:
            st.error("AI 生成失败，请检查配置后重试。")
            st.exception(e)

# -------------------
# 结果展示区域
# -------------------
if st.session_state.keywords or st.session_state.gap or st.session_state.rewritten or st.session_state.questions:
    st.divider()
    st.header("生成结果")

    left_col, right_col = st.columns(2)

    with left_col:
        if st.session_state.keywords:
            with st.expander("1. 岗位关键词", expanded=True):
                st.code(st.session_state.keywords, language="markdown")

        if st.session_state.gap:
            with st.expander("2. 简历分析", expanded=True):
                st.code(st.session_state.gap, language="markdown")

    with right_col:
        if st.session_state.rewritten:
            with st.expander("3. 优化后的简历", expanded=True):
                st.code(st.session_state.rewritten, language="markdown")

        if st.session_state.questions:
            with st.expander("4. 面试问题", expanded=True):
                st.code(st.session_state.questions, language="markdown")


        final_result = f"""
# 岗位关键词

{st.session_state.keywords}

# 简历分析

{st.session_state.gap}

# 优化后的简历

{st.session_state.rewritten}

# 面试问题

{st.session_state.questions}
"""

        st.download_button(
            label="下载优化结果",
            data=final_result,
            file_name="resume_result.txt",
            mime="text/plain",
            on_click = "ignore"
        )

        with open("langchain_demo_result.txt", "w", encoding="utf-8") as f:
            f.write(final_result)

        st.success("生成完成，结果已保存到 langchain_demo_result.txt")

