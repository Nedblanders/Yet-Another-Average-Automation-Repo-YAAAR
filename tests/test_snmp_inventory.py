import unittest
import importlib.util
import sys
import types

def _missing_flask_socketio() -> bool:
    try:
        return importlib.util.find_spec("flask_socketio") is None
    except (ImportError, ValueError):
        return "flask_socketio" not in sys.modules


if _missing_flask_socketio():
    flask_socketio_stub = types.ModuleType("flask_socketio")

    class SocketIO:  # pragma: no cover - local test shim
        def __init__(self, *args, **kwargs):
            pass

        def init_app(self, *args, **kwargs):
            pass

        def on(self, *args, **kwargs):
            def _decorator(func):
                return func

            return _decorator

        def emit(self, *args, **kwargs):
            return None

    def emit(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    def join_room(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    flask_socketio_stub.SocketIO = SocketIO
    flask_socketio_stub.emit = emit
    flask_socketio_stub.join_room = join_room
    sys.modules["flask_socketio"] = flask_socketio_stub

from yaar.snmp_inventory import (
    CIDR_ROUTE_OIDS,
    IF_TABLE_OIDS,
    IFX_TABLE_OIDS,
    IP_ADDRESS_TABLE_OIDS,
    build_interface_map,
    build_ip_address_map,
    build_routes,
)


def _fallback_map(source):
    return {key: value[1] for key, value in source.items()}


class SnmpInventoryTests(unittest.TestCase):
    def test_build_interface_map_prefers_ifname(self):
        if_oids = _fallback_map(IF_TABLE_OIDS)
        ifx_oids = _fallback_map(IFX_TABLE_OIDS)
        walk_data = {
            f"{if_oids['ifIndex']}.1": "1",
            f"{if_oids['ifDescr']}.1": "GigabitEthernet0/1",
            f"{ifx_oids['ifName']}.1": "Gi0/1",
            f"{ifx_oids['ifAlias']}.1": "Uplink",
            f"{if_oids['ifAdminStatus']}.1": "1",
            f"{if_oids['ifOperStatus']}.1": "1",
            f"{if_oids['ifSpeed']}.1": "1000000000",
            f"{ifx_oids['ifHighSpeed']}.1": "1000",
        }

        interfaces = build_interface_map(walk_data, if_oids, ifx_oids)
        self.assertIn(1, interfaces)
        iface = interfaces[1]
        self.assertEqual(iface.name, "Gi0/1")
        self.assertEqual(iface.alias, "Uplink")
        self.assertEqual(iface.speed_bps, 1_000_000_000)

    def test_build_routes_from_cidr(self):
        route_oids = _fallback_map(CIDR_ROUTE_OIDS)
        walk_data = {
            f"{route_oids['ipCidrRouteDest']}.1": "10.0.0.0",
            f"{route_oids['ipCidrRouteMask']}.1": "255.255.255.0",
            f"{route_oids['ipCidrRouteNextHop']}.1": "10.0.0.1",
            f"{route_oids['ipCidrRouteIfIndex']}.1": "2",
            f"{route_oids['ipCidrRouteProto']}.1": "netmgmt",
        }

        routes = build_routes(walk_data, route_oids)
        self.assertEqual(len(routes), 1)
        route = routes[0]
        self.assertEqual(route.destination, "10.0.0.0")
        self.assertEqual(route.prefix_length, 24)
        self.assertEqual(route.next_hop, "10.0.0.1")
        self.assertEqual(route.if_index, 2)

    def test_build_ip_address_map_length_index(self):
        ip_oids = _fallback_map(IP_ADDRESS_TABLE_OIDS)
        walk_data = {
            f"{ip_oids['ipAddressIfIndex']}.1.4.192.0.2.1": "7",
            f"{ip_oids['ipAddressPrefix']}.1.4.192.0.2.1": (
                "1.3.6.1.2.1.4.32.1.5.7.1.24"
            ),
        }

        addresses, used = build_ip_address_map(walk_data, ip_oids)
        self.assertTrue(used)
        self.assertIn(7, addresses)
        entry = addresses[7][0]
        self.assertEqual(entry.ip, "192.0.2.1")
        self.assertEqual(entry.prefix_length, 24)


if __name__ == "__main__":
    unittest.main()
