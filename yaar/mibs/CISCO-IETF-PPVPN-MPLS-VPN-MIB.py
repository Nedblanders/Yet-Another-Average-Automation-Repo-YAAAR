# SNMP MIB module (CISCO-IETF-PPVPN-MPLS-VPN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PPVPN-MPLS-VPN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:34 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(mplsVpnVrfConfHighRouteThreshold,
 mplsVpnVrfPerfCurrNumRoutes) = mibBuilder.importSymbols(
    "MPLS-VPN-MIB",
    "mplsVpnVrfConfHighRouteThreshold",
    "mplsVpnVrfPerfCurrNumRoutes")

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

ciscoMplsVpnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999)
)
if mibBuilder.loadTexts:
    ciscoMplsVpnMIB.setRevisions(
        ("2003-04-17 12:00",)
    )
if mibBuilder.loadTexts:
    ciscoMplsVpnMIB.setLastUpdated("200304171200Z")
if mibBuilder.loadTexts:
    ciscoMplsVpnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMplsVpnMIB.setContactInfo(" Cisco Systems, Inc. Postal: Customer Service 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-snmp@cisco.com ch-mpls-mib-team@cisco.com ")
if mibBuilder.loadTexts:
    ciscoMplsVpnMIB.setDescription("This MIB is an extension of the MPLS-VPN-MIB. It contains a new notification, mplsNumVrfRouteMaxThreshCleared, which was added with MPLS-VPN-MIB-DRAFT-05.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CMplsVpnNotifs_ObjectIdentity = ObjectIdentity
cMplsVpnNotifs = _CMplsVpnNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0)
)
_CMplsVpnObjects_ObjectIdentity = ObjectIdentity
cMplsVpnObjects = _CMplsVpnObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1)
)
_CMplsVpnConform_ObjectIdentity = ObjectIdentity
cMplsVpnConform = _CMplsVpnConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2)
)
_CMplsVpnCompliances_ObjectIdentity = ObjectIdentity
cMplsVpnCompliances = _CMplsVpnCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1)
)
_CMplsVpnGroups_ObjectIdentity = ObjectIdentity
cMplsVpnGroups = _CMplsVpnGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 2)
)

# Managed Objects groups


# Notification objects

cMplsNumVrfRouteMaxThreshCleared = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0, 1)
)
cMplsNumVrfRouteMaxThreshCleared.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfPerfCurrNumRoutes"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfHighRouteThreshold"))
)
if mibBuilder.loadTexts:
    cMplsNumVrfRouteMaxThreshCleared.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMplsNumVrfRouteMaxThreshCleared.setDescription("This notification is generated only after the number of routes contained by the specified VRF reaches or attempts to exceed the maximum allowed value as indicated by mplsVrfMaxRouteThreshold, and then falls below this value. The emission of this notification informs the operator that the error condition has been cleared without the operator having to query the device.")


# Notifications groups

cMplsVpnNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 2, 1)
)
cMplsVpnNotificationGroup.setObjects(
    ("CISCO-IETF-PPVPN-MPLS-VPN-MIB", "cMplsNumVrfRouteMaxThreshCleared")
)
if mibBuilder.loadTexts:
    cMplsVpnNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMplsVpnNotificationGroup.setDescription("Objects required for CISCO MPLS VPN notifications.")


# Agent capabilities


# Module compliance

cMplsVpnCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1)
)
cMplsVpnCompliance.setObjects(
    ("CISCO-IETF-PPVPN-MPLS-VPN-MIB", "cMplsVpnNotificationGroup")
)
if mibBuilder.loadTexts:
    cMplsVpnCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMplsVpnCompliance.setDescription("Compliance statement for agents that support the CISCO MPLS VPN MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PPVPN-MPLS-VPN-MIB",
    **{"ciscoMplsVpnMIB": ciscoMplsVpnMIB,
       "cMplsVpnNotifs": cMplsVpnNotifs,
       "cMplsNumVrfRouteMaxThreshCleared": cMplsNumVrfRouteMaxThreshCleared,
       "cMplsVpnObjects": cMplsVpnObjects,
       "cMplsVpnConform": cMplsVpnConform,
       "cMplsVpnCompliances": cMplsVpnCompliances,
       "cMplsVpnCompliance": cMplsVpnCompliance,
       "cMplsVpnGroups": cMplsVpnGroups,
       "cMplsVpnNotificationGroup": cMplsVpnNotificationGroup}
)
