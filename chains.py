from langchain_core.prompts import PromptTemplate
from llm_config import create_llm


llm = create_llm()


job_keywords_prompt = PromptTemplate(
    input_variables=["target_job"],
    template="""
你是一个专业的求职顾问。

请分析下面的目标岗位，提取岗位关键词。

目标岗位：
{target_job}

请输出：
1. 核心技能关键词
2. 岗位职责关键词
3. 简历中应该体现的能力
4. 适合写进简历的关键词
"""
)

step1_chain = job_keywords_prompt | llm


def generate_keywords(target_job):
    result = step1_chain.invoke({
        "target_job": target_job
    })
    return result.content


analyze_resume_prompt = PromptTemplate(
    input_variables=["resume_text", "target_job", "job_keywords"],
    template="""
你是一名专业的简历优化导师。

请根据目标岗位和岗位关键词，分析下面这份简历。

目标岗位：
{target_job}

岗位关键词：
{job_keywords}

简历内容：
{resume_text}

请输出：
1. 简历中已经匹配目标岗位的地方
2. 简历中缺失的技能、关键词或项目经验
3. 需要重点优化的部分
4. 修改建议

要求：
- 不要编造用户没有提供的经历
- 分析要具体
- 尽量结合目标岗位关键词
"""
)

step2_chain = analyze_resume_prompt | llm


def analyze_resume_gap(resume_text, target_job, job_keywords):
    result = step2_chain.invoke({
        "resume_text": resume_text,
        "target_job": target_job,
        "job_keywords": job_keywords
    })
    return result.content


rewrite_resume_prompt = PromptTemplate(
    input_variables=["resume_text", "target_job", "resume_analysis"],
    template="""
你是一名专业的简历改写专家。

请根据目标岗位和简历分析结果，对原始简历进行优化改写。

目标岗位：
{target_job}

简历分析结果：
{resume_analysis}

原始简历：
{resume_text}

请输出优化后的简历内容。

要求：
1. 不要编造用户没有提供的经历
2. 保留原始经历的真实性
3. 突出与目标岗位相关的技能和项目经验
4. 尽量使用更专业、更适合求职简历的表达
5. 如果可以，请适当使用量化表达，但不要虚构数据
"""
)

step3_chain = rewrite_resume_prompt | llm


def rewrite_project_experience(resume_text, target_job, resume_analysis):
    result = step3_chain.invoke({
        "resume_text": resume_text,
        "target_job": target_job,
        "resume_analysis": resume_analysis
    })
    return result.content


interview_questions_prompt = PromptTemplate(
    input_variables=["rewritten_resume", "target_job"],
    template="""
你是一名专业面试官。

请根据目标岗位和优化后的简历，生成可能被问到的面试问题。

目标岗位：
{target_job}

优化后的简历：
{rewritten_resume}

请生成 5 个面试问题。

每个问题请包含：
1. 面试问题
2. 为什么可能会问这个问题
3. 简短答题思路

要求：
- 问题要结合简历内容
- 问题要贴近目标岗位
- 不要生成过于泛泛的问题
"""
)

step4_chain = interview_questions_prompt | llm


def generate_interview_questions(rewritten_resume, target_job):
    result = step4_chain.invoke({
        "rewritten_resume": rewritten_resume,
        "target_job": target_job
    })
    return result.content