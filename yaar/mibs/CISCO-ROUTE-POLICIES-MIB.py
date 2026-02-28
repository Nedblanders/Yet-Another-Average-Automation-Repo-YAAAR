# SNMP MIB module (CISCO-ROUTE-POLICIES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ROUTE-POLICIES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:41 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoRoutePoliciesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 578)
)
if mibBuilder.loadTexts:
    ciscoRoutePoliciesMIB.setRevisions(
        ("2006-08-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoRoutePoliciesMIB.setLastUpdated("200608180000Z")
if mibBuilder.loadTexts:
    ciscoRoutePoliciesMIB.setOrganization("Cisco Systems, Inc. ")
if mibBuilder.loadTexts:
    ciscoRoutePoliciesMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRoutePoliciesMIB.setDescription("This module provides a subtree to define OIDs so that various routing 'policies' used by Cisco routers can be expressed. This module defines only this 'policy' OID space and doesn't define any other object. As an example, these OIDs are required by at least the following MIB objects: inetCidrRoutePolicy ( IP-FORWARD-MIB, RFC4292 ) and mplsL3VpnVrfRteInetCidrPolicy ( MPLS-L3VPN-STD-MIB RCS4382). Both of these objects are defined as OBJECT IDENTIFIERs without any defined semantics, to differentiate between multiple entries to the same destination in the tables inetCidrRoutePolicyTable and mplsL3VpnVrfRteInetCidrTable. These two objects utilise a generalised notion of 'policy' defined in this module. The table inetCidrRouteTable of IP-FORWARD-MIB may list multiple paths pointing out of (either): * different interfaces with the same next-hop ipv6 route 2003::/64 interface gig0/0 2222::1 ipv6 route 2003::/64 interface gig0/1 2222::1 * different interfaces with no next-hop ipv6 route 2003::/64 interface gig0/0 ipv6 route 2003::/64 interface gig0/1 2003::/64 and 2222::1 represent an IPv6 route-prefix and IPv6 next-hop respectively. If these interfaces were in different zones, then the 'InetAddressIPv6z' type next-hop could distinguish them. If they are in the same zone, then the two interfaces refer to the same link. The indices of inetCidrRouteTable are: inetCidrRouteDestType inetCidrRouteDest inetCidrRoutePfxLen inetCidrRoutePolicy inetCidrRouteNextHopType inetCidrRouteNextHop The inetCidrRoutePolicy object, when instantiated with a value from crpPolicyIfIndex, allows us to distinguish the routing table entries mentioned in the examples above. REFERENCE [1] IP-FORWARD-MIB (RFC4292) [2] MPLS-L3VPN-STD-MIB (RFC4382) [3] ifIndex, IF-MIB [4] RFC 4291 IP Version 6 Addressing Architecture, Section 2.2, Text Representation of Addresses. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoRoutePoliciesMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoRoutePoliciesMIBNotifs = _CiscoRoutePoliciesMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 578, 0)
)
_CiscoRoutePoliciesMIBObjects_ObjectIdentity = ObjectIdentity
ciscoRoutePoliciesMIBObjects = _CiscoRoutePoliciesMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 578, 1)
)
_CrpPolicies_ObjectIdentity = ObjectIdentity
crpPolicies = _CrpPolicies_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 578, 1, 1)
)
if mibBuilder.loadTexts:
    crpPolicies.setStatus("current")
if mibBuilder.loadTexts:
    crpPolicies.setDescription("A subtree to define OIDs so that various routing policies used by Cisco routers can be expressed. Such OIDs may serve as additional indices, e.g., as the values of inetCidrRoutePolicy in inetCidrRouteTable, to delineate between multiple routes to the same destination. ")
_CrpPolicyIfIndex_ObjectIdentity = ObjectIdentity
crpPolicyIfIndex = _CrpPolicyIfIndex_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 578, 1, 1, 1)
)
if mibBuilder.loadTexts:
    crpPolicyIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    crpPolicyIfIndex.setReference("inetCidrRouteTable, IP-FORWARD-MIB, RFC4292. ")
if mibBuilder.loadTexts:
    crpPolicyIfIndex.setDescription("This OID specifies a set of policies, one for each ifIndex value. Specifically, the OID value of crpPolicyIfIndex.i is defined such that each inetCidrRouteTable entry for which the instance of inetCidrRoutePolicy has this value, is associated with ifIndex=i, and thereby is distinct for any inetCidrRouteTable entry associated with ifIndex=j. Note that the value of inetCidrRoutePolicy for the latter would be crpPolicyIfIndex.j. This set of policies is appropriate only if an ifIndex value is sufficient to distinguish between routes. ")
_CiscoRoutePoliciesMIBConform_ObjectIdentity = ObjectIdentity
ciscoRoutePoliciesMIBConform = _CiscoRoutePoliciesMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 578, 2)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ROUTE-POLICIES-MIB",
    **{"ciscoRoutePoliciesMIB": ciscoRoutePoliciesMIB,
       "ciscoRoutePoliciesMIBNotifs": ciscoRoutePoliciesMIBNotifs,
       "ciscoRoutePoliciesMIBObjects": ciscoRoutePoliciesMIBObjects,
       "crpPolicies": crpPolicies,
       "crpPolicyIfIndex": crpPolicyIfIndex,
       "ciscoRoutePoliciesMIBConform": ciscoRoutePoliciesMIBConform}
)
