import sys, math
sys.path.insert(0, '.')
import src.graph as graph

orig = graph.AttendanceLedger.prior_weight_at
def patched(self, structure_id, p_new, z):
    try:
        return orig(self, structure_id, p_new, z)
    except ValueError:
        print('DOMAIN ERROR: sid', structure_id, 'p_new', p_new, 'z', z)
        print('n~', self._n_now(), 'N1~', self._n1_now(),
              'n_raw', self._n_raw, 'n1_raw', self._n1_raw,
              'clock', self.clock.events)
        held = [(sid, e['att'], e['n1_held'], round(self._decayed(e['a_raw'], e['a_stamp']),3)) for sid, e in self._structures.items()]
        print('structures:', held)
        raise
graph.AttendanceLedger.prior_weight_at = patched

from src.harness import main
main(['--gym', 'threetier', '--ticks', '1260', '--seed', '1', '--run-id', 'tt-crash-probe2'])
