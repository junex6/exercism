class Record:
    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.children = []


def _validate(records):
    record_ids = [record.record_id for record in records]
    parent_ids = [record.parent_id for record in records]

    if max(record_ids) != len(set(record_ids))-1 or (record_ids[0] != 0 and parent_ids[0] != 0):
        raise ValueError("Record id is invalid or out of order.")

    for record, parent in zip(record_ids, parent_ids):
        if record == 0 and parent != 0:
            raise ValueError("Node parent_id should be smaller than its record_id.")
        if parent > record:
            raise ValueError("Node parent_id should be smaller than its record_id.")
        if parent == record and parent != 0:
            raise ValueError("Only root should have equal record and parent id.")

    return record_ids, parent_ids


def BuildTree(records):
    if not records:
        return None

    sorted_records = sorted(records, key=lambda x: (x.parent_id, x. record_id))
    record_ids, parent_ids = _validate(sorted_records)
    
    nodes = {record: Node(record) for record in record_ids}
    
    for record, parent in zip(record_ids, parent_ids):
        if record != 0:
            nodes[parent].children.append(nodes[record])

    return nodes[0]
    

    # root = None
    # records.sort(key=lambda x: x.record_id)
    # ordered_id = [i.record_id for i in records]
    # if records:
    #     if ordered_id[-1] != len(ordered_id) - 1:
    #         raise ValueError('broken tree')
    #     if ordered_id[0] != 0:
    #         raise ValueError('invalid')
    # trees = []
    # parent = {}
    # for i in range(len(ordered_id)):
    #     for j in records:
    #         if ordered_id[i] == j.record_id:
    #             if j.record_id == 0:
    #                 if j.parent_id != 0:
    #                     raise ValueError('error!')
    #             if j.record_id < j.parent_id:
    #                 raise ValueError('something went wrong!')
    #             if j.record_id == j.parent_id:
    #                 if j.record_id != 0:
    #                     raise ValueError('error!')
    #             trees.append(Node(ordered_id[i]))
    # for i in range(len(ordered_id)):
    #     for j in trees:
    #         if i == j.node_id:
    #             parent = j
    #     for j in records:
    #         if j.parent_id == i:
    #             for k in trees:
    #                 if k.node_id == 0:
    #                     continue
    #                 if j.record_id == k.node_id:
    #                     child = k
    #                     parent.children.append(child)
    # if len(trees) > 0:
    #     root = trees[0]
    # return root
