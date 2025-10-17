import post_syn_process
import constants
import os

INSTANCE_DIR = os.path.join(constants.ROOT_DIR, "instances/")

case_names = ["RESIDUAL"]

instances_list = ["proj_" + case_name for case_name in case_names]

post_syn_process.backup_verilog(INSTANCE_DIR, instances_list=instances_list)
# post_syn_process.backup_log(INSTANCE_DIR, instances_list=instances_list)

post_syn_process.to_spinal_others(INSTANCE_DIR, case_names=case_names)

# to_spinal_blocks(INSTANCE_DIR, ids=list(range(-1, 25)))
# launch_one_spinal_sim(0)
# launch_one_spinal_sim(1)
# print(f"Latency is {get_latency(0)}")
# print(f"Latency is {get_latency(1)}")


# inplace_replace(os.path.join(ROOT_DIR, "instances"), mode="optimal", instances_list=["proj_ATTN0"])
