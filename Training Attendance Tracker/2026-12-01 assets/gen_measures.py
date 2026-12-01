"""Measure definitions for the evaluation tables (names unchanged; visuals bind to them).

F = % of respondents scoring 1 (rating 4-5 or correct true/false), over respondents who answered.
T = % of respondents giving a text answer, over respondents who answered.
N = number of respondents who answered the module (sample).
"""
import json, sys

EB, IS = "training_evaluation_eb", "training_evaluation_IS"
PCT = "0%;-0%;0%"

eb = [
 ("Module 1 Client Sample","N","prior_training_investment_readiness",None),
 ("Module 2 Client Sample","N","prior_bookkeeping_training",None),
 ("Module 3 Client Sample","N","prior_bmc_training",None),
 ("Module 4 Client Sample","N","prior_sales_market_training",None),
 ("Previously participated in any training related to investment readiness","T","prior_training_investment_readiness","yes"),
 ("Investment readiness topic relevant to business","T","investment_readiness_relevance","Very_relevant"),
 ("Satisfied with the overall training session","F","overall_training_satisfaction_rating",None),
 ("Satisfied you are with session's trainer","F","trainer_satisfaction_rating",None),
 ("Previously participated in any training related to bookkeeping","T","prior_bookkeeping_training","yes"),
 ("BK Satisfied with the overall training session","F","bk_training_satisfaction_overall_rating",None),
 ("BK satisfied with session's trainer.","F","bk_training_satisfaction_trainer_rating",None),
 ("BK relevant topic","T","bk_howrelevant_topic","Very_relevant"),
 ("BMC Previously participated in any training related to business model canvas","T","prior_bmc_training","yes"),
 ("BMC Satisfied with the overall training session","F","bmc_training_overall_satisfaction",None),
 ("BMC satisfied with session's trainer.","F","mbc_trainer_satisfaction_rating",None),
 ("BMC relevant topic","T","bmc_howrelevant_topic","Very_relevant"),
 ("BMC Previously participated in any training related to sales and marketing","T","prior_sales_market_training","yes"),
 ("SM Satisfied with the overall training session","F","sales_market_overall_training_satisfaction_rating",None),
 ("SM satisfied with session's trainer.","F","sales_market_trainer_satisfaction_rating",None),
 ("SM relevant topic","T","sales_market_relevant_topic","Very_relevant"),
 ("Thoughts influence feelings, which influence actions","F","understands_think_feel_do_cycle",None),
 ("Vision provide direction and action opportunities","F","vision_provides_direction_and_action",None),
 ("Thoughts feelings_actions_understanding_rating","F","thoughts_feelings_actions_understanding_rating",None),
 ("Vision webs creation ability rating","F","vision_webs_creation_ability_rating",None),
 ("Drawing my tree of life","F","tree_of_life_reflection_benefit",None),
 ("Limiting belief makes a person believe in themselves (False)","F","limiting_belief_definition_correct",None),
 ("Roots strength identification ability_rating","F","roots_strength_identification_ability_rating",None),
 ("Limiting_belief reframing_ability_rating","F","limiting_belief_reframing_ability_rating",None),
 ("Being reactive taking initiative and acting intentionally (False)","F","reactive_definition_correct",None),
 ("Active listening full concentration thoughtful response","F","active_listening_definition_correct",None),
 ("Proactive solution_finding_rating","F","proactive_solution_finding_rating",None),
 ("Social norms_stereotypes_management_rating","F","social_norms_stereotypes_management_rating",None),
 ("Failure is a perception (how you see an experience)","F","failure_perception_definition_correct",None),
 ("Letting go of past hurts makes space for new beliefs","F","past_hurts_growth_perspective_correct",None),
 ("Past failure learning_ability rating","F","past_failure_learning_ability_rating",None),
 ("Past failure hurts_release_ability rating","F","past_failure_hurts_release_ability_rating",None),
 ("Investment plan - record-keeping tool (False)","F","is_invst_plan_record_keeping_tool",None),
 ("Investment plan - potential buyers/sellers (False)","F","does_invst_plan_contains_buyers_suppliers",None),
 ("Investment plan - list equipment and tools","F","does_invst_plan_contains_equip_purchases",None),
 ("Record-keeping done when you have time (False)","F","do_bk_when_time_allows",None),
 ("Record-keeping done regularly (daily)","F","bk_done_regularly",None),
 ("Record-keeping done for large businesses (False)","F","bk_only_meant_for_large_biz",None),
 ("Sales & Marketing connecting buyers and sellers","F","sales_market_is_buyer_seller_connection",None),
 ("Sales & Marketing is only for Agri-Business (False)","F","sales_market_is_agri_business_service",None),
 ("Sales & Marketing is all about compliance (False)","F","sales_market_is_compliance_with_regulations",None),
 ("BMC is for dealing with suppliers of raw materials (False)","F","bmc_is_model_supplier_management",None),
 ("BMC is hiring talented employees to produce (False)","F","bmc_is_model_hiring_process",None),
 ("BMC describes the value offered and how it is created and delivered","F","bmc_is_model_value_creation",None),
]

LY = ["Generating_viable_biz_idea","Identify_biz_start_up_needs","Starting_saving","Develop_business_plan",
      "Develop_investment_plan","Opening_a_bank_account","Register_my_business","Be_tax_compliant",
      "Start_launch_the_business","Develop_sales_market_strategy"]
LY_NAME = {"Generating_viable_biz_idea":"Generating viable biz idea","Identify_biz_start_up_needs":"Identify biz start up needs",
 "Starting_saving":"Starting saving","Develop_business_plan":"Develop business plan","Develop_investment_plan":"Develop investment plan",
 "Opening_a_bank_account":"Opening a bank account","Register_my_business":"Register my business","Be_tax_compliant":"Be tax compliant",
 "Start_launch_the_business":"Start launch the business","Develop_sales_market_strategy":"Develop sales market strategy"}
PEER_NAME = {  # existing measure names (mixed casing kept)
 "Generating_viable_biz_idea":["peer_confident Generating viable biz idea IS"],
 "Identify_biz_start_up_needs":["peer_confident Identify biz start up needs IS"],
 "Starting_saving":["peer_confident Starting saving IS","Peer confident Starting saving IS"],
 "Develop_business_plan":["Peer confident Develop business plan IS"],
 "Develop_investment_plan":["Peer confident Develop investment plan IS"],
 "Opening_a_bank_account":["Peer confident Opening a bank account IS"],
 "Register_my_business":["Peer confident Register my business IS"],
 "Be_tax_compliant":["Peer confident Be tax compliant IS"],
 "Start_launch_the_business":["peer_confident Start launch the business IS"],
 "Develop_sales_market_strategy":["peer_confident Develop sales market strategy IS"]}

is_ = [
 ("Module 1 Client Sample (IS)","N","prior_bz_ideation_training",None),
 ("Module 2 Client Sample (IS)","N","prior_training_investment_readiness",None),
 ("Module 3 Client Sample (IS)","N","prior_bz_planning_training",None),
 ("Module 4 Client Sample (IS)","N","prior_market_entry_training",None),
 ("Module Peer-learning Sample (IS)","N","entrepreneur_interaction_improved_goal_plan",None),
 ("BI Previously participated in any training related to business ideation","T","prior_bz_ideation_training","yes"),
 ("INV Previously participated in any training related to investment rediness","T","prior_training_investment_readiness","yes"),
 ("BP Previously participated in any training related to business planning","T","prior_bz_planning_training","yes"),
 ("ME Previously participated in any training related to business planning","T","prior_market_entry_training","yes"),
 ("BI Satisfied with the overall training session","F","bi_training_satisfaction_rating",None),
 ("INV Satisfied with the overall training session","F","inv_training_session_satisfaction_rating",None),
 ("BP Satisfied with the overall training session","F","bp_training_session_satisfaction_rating",None),
 ("ME Satisfied with the overall training session","F","me_session_satisfaction_rating",None),
 ("BI satisfied with session's trainer.","F","bi_trainer_satisfaction_rating",None),
 ("INV satisfied with session's trainer.","F","inv_trainer_satisfaction_rating",None),
 ("BP satisfied with session's trainer.","F","bp_trainer_satisfaction_rating",None),
 ("ME satisfied with session's trainer.","F","me_trainer_satisfaction_rating",None),
 ("BI Relevant Topic","T","bi_relevant_topic","Very_relevant"),
 ("INV relevant topic","T","investment_readiness_relevant_topic","Very_relevant"),
 ("BP relevant topic","T","bp_relevant_topic","Very_relevant"),
 ("ME relevant topic","T","me_relevant_topic","Very_relevant"),
 ("Entrepreneur interaction improved goal_plan","F","entrepreneur_interaction_improved_goal_plan",None),
 ("Confidence in achieving goals rating","F","confidence_in_achieving_goals_rating",None),
 ("Think Feel Do Cycle_IS","F","understands_think_feel_do_cycle",None),
 ("Vision provide direction and action_IS","F","vision_provides_direction_and_action",None),
 ("Thoughts feelings_actions_understanding_rating_IS","F","thoughts_feelings_actions_understanding_rating",None),
 ("Vision webs creation ability rating_IS","F","vision_webs_creation_ability_rating",None),
 ("Drawing my tree of life_IS","F","tree_of_life_reflection_benefit",None),
 ("Limiting belief_definition_correct_IS","F","limiting_belief_definition_correct",None),
 ("Roots strength identification ability_rating_IS","F","roots_strength_identification_ability_rating",None),
 ("Limiting_belief reframing_ability_rating_IS","F","limiting_belief_reframing_ability_rating",None),
 ("Reactive definition correct_IS","F","reactive_definition_correct",None),
 ("Active listening_definition_correct_IS","F","active_listening_definition_correct",None),
 ("Proactive solution_finding_rating_IS","F","proactive_solution_finding_rating",None),
 ("Social norms_stereotypes_management_rating_IS","F","social_norms_stereotypes_management_rating",None),
 ("Failure perception definition_correct_IS","F","failure_perception_definition_correct",None),
 ("Past hurts_growth_perspective correct_IS","F","past_hurts_growth_perspective_correct",None),
 ("Past failure learning_ability rating_IS","F","past_failure_learning_ability_rating",None),
 ("Past failure hurts_release_ability rating_IS","F","past_failure_hurts_release_ability_rating",None),
 ("Benefits of saving Rating","F","saving_culture_benefits_rating",None),
 ("Ability to set next steps to achieve goals rating_IS","F","goal_next_steps_setting_ability_rating",None),
 ("Capacity two week action planning ability rating_IS","F","two_week_action_planning_ability_rating",None),
 ("Viable idea feasible","F","is_business_idea_feasible",None),
 ("Viable idea EB with potential_False","F","is_business_idea_existing",None),
 ("Viable idea offers something unique or better","F","is_business_idea_unique",None),
 ("Business plan is a doc (False)","F","is_business_plan_historical_reference",None),
 ("Business plan is logbook roadmap (False)","F","is_business_plan_roadmap",None),
 ("Business plan comprehensive roadmap","F","is_business_plan_comprehensive_roadmap",None),
 ("Invest plan - List equipments and tools","F","does_invst_plan_contains_equip_purchases",None),
 ("Invest plan - potential buyers and suppliers (False)","F","does_invst_plan_contains_buyers_suppliers",None),
 ("Invest plan - record-keeping tool (False)","F","invst_plan_is_record_keeping_tool",None),
 ("Generate a viable business idea rating","F","business_idea_generation_rating",None),
 ("What makes a good idea rating","F","good_business_idea_rating",None),
 ("Ideation tools & techniques Rating","F","business_ideation_tools_rating",None),
 ("Common mistakes choosing an idea Rating","F","business_idea_mistakes_rating",None),
 ("Bootstrapping Rating","F","bi_bootstrapping_knowledge_rating",None),
 ("Identify strengths from my roots Rating","F","roots_strength_identification_ability_rating",None),
 ("SWOT analysis Rating","F","bp_swot_analysis_understanding_rating",None),
 ("Sales strategy Rating","F","bp_sales_strategy_knowledge_rating",None),
 ("Financial projections Rating","F","bp_financial_projections_understanding_rating",None),
 ("Market analysis Rating","F","bp_market_analysis_understanding_rating",None),
 ("Importance of a business plan Rating","F","bp_business_plan_importance_knowledge_rating",None),
 ("Seed Capital Rating","F","seed_capital_understanding_rating",None),
 ("Inkomoko requirements Rating","F","inkomoko_investment_eligibility_rating",None),
 ("Investment plan Rating","F","investment_plan_understanding_rating",None),
 ("Compliance for investment Rating","F","investment_compliance_diversion_rating",None),
 ("Market Research Rating","F","me_market_research_understanding_rating",None),
 ("Traditional & digital marketing rating","F","me_marketing_knowledge_rating",None),
 ("4-Ps of marketing rating","F","me_four_ps_understanding_rating",None),
 ("Sales funnels rating","F","me_sales_funnel_understanding_rating",None),
 ("Marketing strategies rating","F","me_market_entry_knowledge_rating",None),
]
for s in LY:
    is_.append((f"{LY_NAME[s]} IS","F",f"learn_yes_{s}",None))
    for n in PEER_NAME[s]:
        is_.append((n,"F",f"peer_confident_areas_{s}",None))

def dax(t, kind, col, val):
    ans = f"CALCULATE ( COUNTROWS ( {t} ), NOT ISBLANK ( {t}[{col}] ) )"
    if kind == "N":
        return ans, "0", f"Respondents who answered {col} (module sample)."
    cond = f"{t}[{col}] = 1" if kind == "F" else f'{t}[{col}] = "{val}"'
    expr = (f"VAR _answered =\n    {ans}\n"
            f"VAR _positive =\n    CALCULATE ( COUNTROWS ( {t} ), {cond} )\n"
            f"RETURN\n    DIVIDE ( _positive + 0, _answered )")
    what = "rating 4-5 / correct answer" if kind == "F" else f'answer "{val}"'
    return expr, PCT, f"% of respondents with {what} on {col}, out of those who answered it."

defs = []
for t, spec in ((EB, eb), (IS, is_)):
    for name, kind, col, val in spec:
        e, f, d = dax(t, kind, col, val)
        defs.append({"table": t, "name": name, "expression": e, "format": f, "description": d, "column": col})
defs.append({"table": "training_module_info", "name": "Market Entry",
             "expression": "COALESCE ( SUM ( training_module_info[Market_Entry] ), 0 )", "format": "0",
             "description": "Clients who attended Market Entry.", "column": "Market_Entry"})
json.dump(defs, open(sys.argv[1], "w", encoding="utf-8"), indent=1)
print(len(defs), "measures")
