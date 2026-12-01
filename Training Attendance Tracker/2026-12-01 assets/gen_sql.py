"""Generate the evaluation SQL for the Training Attendance Tracker model.

Rule: unanswered questions stay NULL (blank in Power BI), so % measures can use
"answered" as denominator. Ratings 4-5 = 1, 1-3 = 0. True/false items = 1 when
the answer matches the key below, else 0.
"""
import json, sys, os

R, P = "R", "P"
def B(key): return ("B", key)   # Nullable(Bool) column, key = true/false
def S(key): return ("S", key)   # Nullable(String) '1'/'0' column

EB = [
 ("uid",P),("CompletionDate",P),("num_training",P),("business_operational",P),
 ("prior_training_investment_readiness",P),
 ("does_invst_plan_contains_equip_purchases",B("true")),
 ("does_invst_plan_contains_buyers_suppliers",B("false")),
 ("is_invst_plan_record_keeping_tool",B("false")),
 ("understands_think_feel_do_cycle",S("1")),("vision_provides_direction_and_action",S("1")),
 ("thoughts_feelings_actions_understanding_rating",R),("vision_webs_creation_ability_rating",R),
 ("rate_biz_registration_knowledge",R),("inkomoko_investment_eligibility_rating",R),
 ("cash_flow_management_rating",R),("investment_compliance_diversion_rating",R),
 ("investment_plan_dev_rating",R),("overall_training_satisfaction_rating",R),("trainer_satisfaction_rating",R),
 ("invest_training_feedback_comments",P),("investment_readiness_relevance",P),
 ("tree_of_life_reflection_benefit",S("1")),("limiting_belief_definition_correct",S("0")),
 ("prior_bookkeeping_training",P),
 ("do_bk_when_time_allows",B("false")),("bk_done_regularly",B("true")),("bk_only_meant_for_large_biz",B("false")),
 ("roots_strength_identification_ability_rating",R),("limiting_belief_reframing_ability_rating",R),
 ("bk_sales_recording_rating",R),("bk_expenses_recording_rating",R),("bk_profit_calculation_rating",R),
 ("bk_debt_management_rating",R),("bk_stock_management_rating",R),
 ("bk_training_satisfaction_overall_rating",R),("bk_training_satisfaction_trainer_rating",R),
 ("bk_training_feedback_comments",P),("bk_howrelevant_topic",P),
 ("reactive_definition_correct",S("0")),("active_listening_definition_correct",S("1")),("prior_bmc_training",P),
 ("bmc_is_model_supplier_management",B("false")),("bmc_is_model_hiring_process",B("false")),("bmc_is_model_value_creation",B("true")),
 ("proactive_solution_finding_rating",R),("social_norms_stereotypes_management_rating",R),
 ("bmc_value_proposition_rating",R),("bmc_customer_segments_rating",R),("bmc_revenue_streams_rating",R),
 ("bmc_channels_rating",R),("bmc_key_activities_rating",R),("bmc_training_overall_satisfaction",R),("mbc_trainer_satisfaction_rating",R),
 ("bmc_training_feedback_comments",P),("bmc_howrelevant_topic",P),
 ("failure_perception_definition_correct",S("1")),("past_hurts_growth_perspective_correct",S("0")),("prior_sales_market_training",P),
 ("sales_market_is_buyer_seller_connection",B("true")),("sales_market_is_agri_business_service",B("false")),
 ("sales_market_is_compliance_with_regulations",B("false")),
 ("past_failure_learning_ability_rating",R),("past_failure_hurts_release_ability_rating",R),
 ("sales_market_understanding_of_buyers_rating",R),("sales_market_knowledge_of_suppliers_rating",R),
 ("sales_market_understanding_of_supply_chain_rating",R),("sales_market_understanding_of_value_chain_rating",R),
 ("sales_market_knowledge_of_swot_analysis_rating",R),("sales_market_overall_training_satisfaction_rating",R),
 ("sales_market_trainer_satisfaction_rating",R),
 ("sales_market_training_feedback_comments",P),   # free text (was wrongly scored as a rating)
 ("sales_market_relevant_topic",P),("survey_name",P),
]

IS = [
 ("uid",P),("CompletionDate",P),("survey_name",P),("num_training",P),
 ("understands_think_feel_do_cycle",S("1")),("vision_provides_direction_and_action",S("1")),
 ("prior_bz_ideation_training",P),
 ("thoughts_feelings_actions_understanding_rating",R),("vision_webs_creation_ability_rating",R),
 ("bi_training_satisfaction_rating",R),("bi_trainer_satisfaction_rating",R),("bi_relevant_topic",P),
 ("is_business_idea_feasible",B("true")),("is_business_idea_existing",B("false")),("is_business_idea_unique",B("true")),
 ("business_idea_generation_rating",R),("good_business_idea_rating",R),("business_ideation_tools_rating",R),
 ("business_idea_mistakes_rating",R),("bi_bootstrapping_knowledge_rating",R),
 ("tree_of_life_reflection_benefit",S("1")),("limiting_belief_definition_correct",S("0")),
 ("roots_strength_identification_ability_rating",R),("limiting_belief_reframing_ability_rating",R),
 ("is_business_plan_historical_reference",B("false")),("is_business_plan_roadmap",B("false")),
 ("is_business_plan_comprehensive_roadmap",B("true")),
 ("prior_bz_planning_training",P),("bp_training_session_satisfaction_rating",R),("bp_trainer_satisfaction_rating",R),
 ("bp_relevant_topic",P),
 ("bp_swot_analysis_understanding_rating",R),("bp_sales_strategy_knowledge_rating",R),
 ("bp_financial_projections_understanding_rating",R),("bp_market_analysis_understanding_rating",R),
 ("bp_business_plan_importance_knowledge_rating",R),
 ("reactive_definition_correct",S("0")),("active_listening_definition_correct",S("1")),
 ("prior_training_investment_readiness",P),
 ("proactive_solution_finding_rating",R),("social_norms_stereotypes_management_rating",R),
 ("inv_trainer_satisfaction_rating",R),("inv_training_session_satisfaction_rating",R),
 ("investment_readiness_relevant_topic",P),
 ("does_invst_plan_contains_equip_purchases",B("true")),("does_invst_plan_contains_buyers_suppliers",B("false")),
 ("invst_plan_is_record_keeping_tool",B("false")),
 ("seed_capital_understanding_rating",R),("inkomoko_investment_eligibility_rating",R),
 ("investment_plan_understanding_rating",R),("investment_compliance_diversion_rating",R),("saving_culture_benefits_rating",R),
 ("failure_perception_definition_correct",S("1")),("past_hurts_growth_perspective_correct",S("0")),
 ("prior_market_entry_training",P),
 ("past_failure_learning_ability_rating",R),("past_failure_hurts_release_ability_rating",R),
 ("me_session_satisfaction_rating",R),("me_trainer_satisfaction_rating",R),("me_relevant_topic",P),
 ("is_me_path_to_understanding_new_market",B("true")),("is_me_new_location_introduction",B("true")),
 ("is_me_pivot_method",B("true")),
 ("me_market_research_understanding_rating",R),("me_marketing_knowledge_rating",R),
 ("me_four_ps_understanding_rating",R),("me_sales_funnel_understanding_rating",R),("me_market_entry_knowledge_rating",R),
 ("entrepreneur_interaction_improved_goal_plan",S("1")),("confidence_in_achieving_goals_rating",R),
 ("goal_next_steps_setting_ability_rating",R),("two_week_action_planning_ability_rating",R),
] + [(f"{p}_{s}",P) for p in ("learn_yes","peer_confident_areas") for s in (
 "Generating_viable_biz_idea","Identify_biz_start_up_needs","Starting_saving","Develop_business_plan",
 "Develop_investment_plan","Opening_a_bank_account","Register_my_business","Be_tax_compliant",
 "Start_launch_the_business","Develop_sales_market_strategy")]

def expr(a, col, kind):
    q = f"{a}.`{col}`"
    if kind == P: return f"{q}"
    if kind == R: return f"multiIf(isNull({q}), NULL, {q} >= 4, 1, 0)"
    k, key = kind
    if k == "B": return f"multiIf(isNull({q}), NULL, {q} = {key}, 1, 0)"
    if k == "S": return f"multiIf(isNull({q}), NULL, {q} = '{key}', 1, 0)"

CLIENTS = ("(SELECT new_uid, argMax(cd_recruitment_year, SubmissionDate) AS cd_recruitment_year, "
           "argMax(location, SubmissionDate) AS location FROM reporting.clients GROUP BY new_uid)")

def build(spec, table, a, title):
    lines = [f"-- {title}",
             "-- Unanswered questions stay NULL. Ratings 4-5 = 1, 1-3 = 0. True/false items = 1 when answered correctly.",
             "SELECT"]
    body = [f"    {expr(a, c, k)} AS `{c}`" for c, k in spec]
    body += ["    c.cd_recruitment_year AS cd_recruitment_year", "    c.location AS location"]
    lines.append(",\n".join(body))
    lines.append(f"FROM reporting.{table} {a}")
    lines.append(f"LEFT JOIN {CLIENTS} c ON c.new_uid = {a}.uid")
    return "\n".join(lines)

def m(sql):
    s = sql.replace('"', '""').replace("\n", "#(lf)")
    return ('let\n    Source = Odbc.Query("dsn=Clickhouse", "' + s + '"),\n'
            '    #"Replaced value" = Table.ReplaceValue(Source, "_", " ", Replacer.ReplaceText, {"location"})\n'
            'in\n    #"Replaced value"')

if __name__ == "__main__":
    out = sys.argv[1]
    eb = build(EB, "trainingevaluationexistingbusiness", "teb", "Training Evaluation EB")
    is_ = build(IS, "trainingevaluationideastagebusiness", "tis", "Training Evaluation Idea Stage")
    open(os.path.join(out, "eb.sql"), "w", encoding="utf-8").write(eb)
    open(os.path.join(out, "is.sql"), "w", encoding="utf-8").write(is_)
    open(os.path.join(out, "eb.m"), "w", encoding="utf-8").write(m(eb))
    open(os.path.join(out, "is.m"), "w", encoding="utf-8").write(m(is_))
    json.dump({"eb": [c for c,_ in EB], "is": [c for c,_ in IS]}, open(os.path.join(out, "cols.json"), "w"))
    print("ok", len(EB), len(IS))
