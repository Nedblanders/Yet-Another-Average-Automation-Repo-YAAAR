# SNMP MIB module (CISCO-NETINT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NETINT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:21 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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

ciscoNetintMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490)
)
if mibBuilder.loadTexts:
    ciscoNetintMIB.setRevisions(
        ("2005-09-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNetintMIB.setLastUpdated("200509260000Z")
if mibBuilder.loadTexts:
    ciscoNetintMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNetintMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNetintMIB.setDescription("This MIB module is for Network Interrupt information on Cisco device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoNetintMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNetintMIBNotifs = _CiscoNetintMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 0)
)
_CiscoNetintMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNetintMIBObjects = _CiscoNetintMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 1)
)
_CniThrottle_ObjectIdentity = ObjectIdentity
cniThrottle = _CniThrottle_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 1, 1)
)
_CniThrottleTable_Object = MibTable
cniThrottleTable = _CniThrottleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cniThrottleTable.setStatus("current")
if mibBuilder.loadTexts:
    cniThrottleTable.setDescription("This table provides the network interrupt throttle counter information. An entry in this table is populated for each physical entity in the managed system capable of providing this information.")
_CniThrottleEntry_Object = MibTableRow
cniThrottleEntry = _CniThrottleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 1, 1, 1, 1)
)
cniThrottleEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cniThrottleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cniThrottleEntry.setDescription("An entry containing information about network interrupt throttle counter.")
_CniThrottleCount_Type = Counter32
_CniThrottleCount_Object = MibTableColumn
cniThrottleCount = _CniThrottleCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 1, 1, 1, 1, 1),
    _CniThrottleCount_Type()
)
cniThrottleCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cniThrottleCount.setStatus("current")
if mibBuilder.loadTexts:
    cniThrottleCount.setDescription("This object indicates the number of times network interrupt throttle has become active.")
_CiscoNetintMIBConformance_ObjectIdentity = ObjectIdentity
ciscoNetintMIBConformance = _CiscoNetintMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 2)
)
_CiscoNetintMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNetintMIBCompliances = _CiscoNetintMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 2, 1)
)
_CiscoNetintMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNetintMIBGroups = _CiscoNetintMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 2, 2)
)

# Managed Objects groups

ciscoThrottleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 2, 2, 1)
)
ciscoThrottleGroup.setObjects(
    ("CISCO-NETINT-MIB", "cniThrottleCount")
)
if mibBuilder.loadTexts:
    ciscoThrottleGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoThrottleGroup.setDescription("A collection of object providing network interrupt throttle count.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoNetintMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 490, 2, 1, 1)
)
ciscoNetintMIBCompliance.setObjects(
    ("CISCO-NETINT-MIB", "ciscoThrottleGroup")
)
if mibBuilder.loadTexts:
    ciscoNetintMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetintMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Netint MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NETINT-MIB",
    **{"ciscoNetintMIB": ciscoNetintMIB,
       "ciscoNetintMIBNotifs": ciscoNetintMIBNotifs,
       "ciscoNetintMIBObjects": ciscoNetintMIBObjects,
       "cniThrottle": cniThrottle,
       "cniThrottleTable": cniThrottleTable,
       "cniThrottleEntry": cniThrottleEntry,
       "cniThrottleCount": cniThrottleCount,
       "ciscoNetintMIBConformance": ciscoNetintMIBConformance,
       "ciscoNetintMIBCompliances": ciscoNetintMIBCompliances,
       "ciscoNetintMIBCompliance": ciscoNetintMIBCompliance,
       "ciscoNetintMIBGroups": ciscoNetintMIBGroups,
       "ciscoThrottleGroup": ciscoThrottleGroup}
)
