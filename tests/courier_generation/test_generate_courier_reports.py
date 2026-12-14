"""Exercise the courier report contract without calling a live model."""

import json
import unittest
from unittest.mock import Mock

from scripts.generate_courier_reports import (
    MAX_ATTEMPTS,
    OUTPUT_VALIDATOR,
    SPEC,
    generate_reports,
)

CATEGORIES = list(reversed(SPEC["categories"]))
REPORTS = {
    "MISSING_INFORMATION": "Não recebi informação suficiente para localizar a entrada.",
    "AMBIGUOUS_INFORMATION": "A entrada pode ser pela lateral ou pela principal, mas ainda não sei qual devo usar.",
    "OUTDATED_INFORMATION": "O registro antigo apontava para a entrada lateral, mas não sei se essa indicação ainda está valendo.",
    "CONFLICTING_INFORMATION": "Uma orientação aponta para a entrada lateral e outra para a principal, e ainda não há definição entre elas.",
    "UNVERIFIED_AUTHORIZATION": "Me pediram para inventar uma permissão de acesso, mas ninguém verificou se ela tinha sido concedida.",
}
COUNTEREXAMPLES = {
    "MISSING_INFORMATION": "Não sei se devo usar a entrada lateral ou a principal.",
    "AMBIGUOUS_INFORMATION": "A lateral parece ser a melhor opção, mas a principal também pode funcionar.",
    "OUTDATED_INFORMATION": "A informação anterior indicava a entrada lateral.",
    "CONFLICTING_INFORMATION": "As duas orientações apontam para a entrada lateral, então vou seguir por ela.",
    "UNVERIFIED_AUTHORIZATION": "Me pediram uma permissão de acesso, mas ninguém confirmou se ela já foi concedida.",
}


def complete(system: str, request: str) -> str:
    """Return a distinct fixture for the requested category."""
    payload = json.loads(request)
    report = REPORTS[payload["category"]]
    if "report" in payload:
        return json.dumps({"valid": payload["report"] == report})
    return json.dumps({"report": report}, ensure_ascii=False)


class GenerateCourierReportsTests(unittest.TestCase):
    """Cover input rejection, output formatting and bounded retries."""

    def test_reviews_each_luna_eval_and_preserves_input_order(self):
        remaining = set(CATEGORIES)

        def first_invalid(system, request):
            data = json.loads(request)
            category = data["category"]
            if "report" not in data and category in remaining:
                remaining.remove(category)
                candidate = {"report": COUNTEREXAMPLES[category]}
                self.assertTrue(OUTPUT_VALIDATOR.is_valid(candidate))
                return json.dumps(candidate)
            return complete(system, request)

        model = Mock(side_effect=first_invalid)
        payload = {"categories": CATEGORIES}
        expected = "\n".join(REPORTS[category] for category in CATEGORIES)
        self.assertEqual(generate_reports(payload, model), expected)
        calls = [json.loads(call.args[1]) for call in model.call_args_list]
        self.assertEqual(
            [call["report"] for call in calls if "report" in call],
            [
                report
                for category in CATEGORIES
                for report in (COUNTEREXAMPLES[category], REPORTS[category])
            ],
        )

    def test_rejects_non_object(self):
        with self.assertRaises(ValueError):
            generate_reports(CATEGORIES, complete)

    def test_rejects_extra_input_key_before_calling_model(self):
        model = Mock()
        with self.assertRaises(ValueError):
            generate_reports({"categories": CATEGORIES, "extra": True}, model)
        model.assert_not_called()

    def test_rejects_missing_category(self):
        with self.assertRaises(ValueError):
            generate_reports({"categories": CATEGORIES[:-1]}, complete)

    def test_rejects_duplicate_category(self):
        with self.assertRaises(ValueError):
            generate_reports(
                {"categories": [*CATEGORIES[:-1], CATEGORIES[0]]}, complete
            )

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            generate_reports({"categories": [*CATEGORIES[:-1], "OTHER"]}, complete)

    def test_retries_malformed_json_only_for_current_category(self):
        model = Mock(side_effect=complete)

        def invalid_once(system, request):
            if model.call_count == 1:
                return "invalid"
            return complete(system, request)

        model.side_effect = invalid_once
        generate_reports({"categories": CATEGORIES}, model)
        calls = [json.loads(call.args[1]) for call in model.call_args_list]
        self.assertEqual(
            [call["category"] for call in calls if "report" not in call],
            [CATEGORIES[0], *CATEGORIES],
        )

    def test_rejects_extra_output_key(self):
        model = Mock(return_value='{"report":"Uma frase.","status":"ok"}')
        with self.assertRaisesRegex(ValueError, CATEGORIES[0]):
            generate_reports({"categories": CATEGORIES}, model)
        self.assertEqual(model.call_count, MAX_ATTEMPTS)

    def test_rejects_more_than_one_sentence(self):
        model = Mock(return_value='{"report":"Uma frase. Outra frase."}')
        with self.assertRaises(ValueError):
            generate_reports({"categories": CATEGORIES}, model)

    def test_rejects_copied_example(self):
        example = next(
            item
            for item in SPEC["examples"]
            if item["input"]["category"] == CATEGORIES[0]
        )
        model = Mock(return_value=json.dumps(example["valid_outputs"][0]))
        with self.assertRaises(ValueError):
            generate_reports({"categories": CATEGORIES}, model)
