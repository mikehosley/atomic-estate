"""Compose lessons from validated atoms and explicit mastery evidence."""
from atomic_contract import validate

def compose(atoms, pairs, targets, mastery):
    index={}
    for atom in atoms:
        validate(atom)
        if atom["id"] in index:
            raise ValueError("duplicate atom")
        index[atom["id"]]=atom
    for learn,teach in pairs.items():
        if index[learn]["kind"]!="learnable" or index[teach]["kind"]!="teachable":
            raise ValueError("invalid teaching pair")
    order=[]; visiting=set(); done=set()
    def visit(key):
        if key in visiting:
            raise ValueError("cyclic prerequisites")
        if key in done:
            return
        atom=index[key]
        if atom["kind"]!="learnable":
            raise ValueError("learning prerequisite must be learnable")
        visiting.add(key)
        for dep in atom["dependencies"]:
            visit(dep)
        visiting.remove(key)
        done.add(key)
        evidence=mastery.get(key,{})
        if evidence.get("status")=="mastered" and evidence.get("evidence_ref"):
            return
        teach=pairs[key]
        order.append({"learnable":key,"teachable":teach,
                      "assessment":atom["acceptance"],
                      "prerequisites":atom["dependencies"],
                      "source":atom["source"],
                      "mode":"teach" if evidence.get("status")=="not_mastered" else "diagnose_then_teach"})
    for target in targets:
        visit(target)
    return order
