# SNMP MIB module (CISCO-SWITCH-USAGE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-USAGE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:51 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoSwitchUsageMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201)
)
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIB.setRevisions(
        ("2001-05-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIB.setLastUpdated("200105020000Z")
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-switch-usage-mib@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIB.setDescription("This MIB defines objects related to statistics for the usage of switch fabric. The switch fabric is used by the incoming packets from the line/network to a interface. Such packets are called ingress packets. Counters are maintained for number of ingress packets/ octets switched by the switch fabric for each interface. NOTE: These counters are not counting the total number of incoming packets and octets for a particular interface. Instead only the counts of packets and octets that actually use the switch-fabric are being accounted for by this MIB. Therefore, the counters in this MIB are distinctly different from packet and octet counters found in the IF-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSwitchUsageMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageMIBObjects = _CiscoSwitchUsageMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1)
)
_CiscoSwitchUsageStats_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageStats = _CiscoSwitchUsageStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1)
)
_CswitchUsageStatTable_Object = MibTable
cswitchUsageStatTable = _CswitchUsageStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cswitchUsageStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cswitchUsageStatTable.setDescription("A list of switch resouce usage statistics entries. The statistics will give information on the switch usage by each interface.")
_CswitchUsageStatEntry_Object = MibTableRow
cswitchUsageStatEntry = _CswitchUsageStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1, 1, 1)
)
cswitchUsageStatEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cswitchUsageStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswitchUsageStatEntry.setDescription("Entry contains information of a particular interface in terms of how much switch resource it has used. An entry in this table exists for each ifEntry with an ifType of fastEther(62) for FastEthernet interface and gigabitEthernet (117) for Gigabit interface.")
_CswitchUsageByIngrsIntfPkts_Type = Counter32
_CswitchUsageByIngrsIntfPkts_Object = MibTableColumn
cswitchUsageByIngrsIntfPkts = _CswitchUsageByIngrsIntfPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1, 1, 1, 1),
    _CswitchUsageByIngrsIntfPkts_Type()
)
cswitchUsageByIngrsIntfPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfPkts.setStatus("current")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfPkts.setDescription("The number of ingress packets of a interface which use the switch resource.")
_CswitchUsageByIngrsIntfHCPkts_Type = Counter64
_CswitchUsageByIngrsIntfHCPkts_Object = MibTableColumn
cswitchUsageByIngrsIntfHCPkts = _CswitchUsageByIngrsIntfHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1, 1, 1, 2),
    _CswitchUsageByIngrsIntfHCPkts_Type()
)
cswitchUsageByIngrsIntfHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfHCPkts.setDescription("The number of ingress packets of a interface which use the switch resource. This is a 64 bit (High Capacity) version of the cswitchUsageByIngrsIntfPkts counter for use with SNMP v2c or v3 Managers.")
_CswitchUsageByIngrsIntfOctets_Type = Counter32
_CswitchUsageByIngrsIntfOctets_Object = MibTableColumn
cswitchUsageByIngrsIntfOctets = _CswitchUsageByIngrsIntfOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1, 1, 1, 3),
    _CswitchUsageByIngrsIntfOctets_Type()
)
cswitchUsageByIngrsIntfOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfOctets.setStatus("current")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfOctets.setDescription("The number of ingress octets of a interface which use the switch resource.")
_CswitchUsageByIngrsIntfHCOctets_Type = Counter64
_CswitchUsageByIngrsIntfHCOctets_Object = MibTableColumn
cswitchUsageByIngrsIntfHCOctets = _CswitchUsageByIngrsIntfHCOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 1, 1, 1, 1, 4),
    _CswitchUsageByIngrsIntfHCOctets_Type()
)
cswitchUsageByIngrsIntfHCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfHCOctets.setStatus("current")
if mibBuilder.loadTexts:
    cswitchUsageByIngrsIntfHCOctets.setDescription("The number of ingress octets of a interface which use the switch resource. This is a 64 bit (High Capacity) version of the cswitchUsageByIngrsIntfOctets counter for use with SNMP v2c or v3 Managers.")
_CiscoSwitchUsageMIBNotifyPrefix_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageMIBNotifyPrefix = _CiscoSwitchUsageMIBNotifyPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 2)
)
_CiscoSwitchUsageMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageMIBNotifications = _CiscoSwitchUsageMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 2, 0)
)
_CiscoSwitchUsageMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageMIBConformance = _CiscoSwitchUsageMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 3)
)
_CiscoSwitchUsageMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageMIBCompliances = _CiscoSwitchUsageMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 3, 1)
)
_CiscoSwitchUsageMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSwitchUsageMIBGroups = _CiscoSwitchUsageMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 3, 2)
)

# Managed Objects groups

ciscoSwitchUsageMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 3, 2, 1)
)
ciscoSwitchUsageMIBGroup.setObjects(
      *(("CISCO-SWITCH-USAGE-MIB", "cswitchUsageByIngrsIntfPkts"),
        ("CISCO-SWITCH-USAGE-MIB", "cswitchUsageByIngrsIntfHCPkts"),
        ("CISCO-SWITCH-USAGE-MIB", "cswitchUsageByIngrsIntfOctets"),
        ("CISCO-SWITCH-USAGE-MIB", "cswitchUsageByIngrsIntfHCOctets"))
)
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIBGroup.setDescription("The Object Group for switch usage statistics")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSwitchUsageMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 201, 3, 1, 1)
)
ciscoSwitchUsageMIBCompliance.setObjects(
    ("CISCO-SWITCH-USAGE-MIB", "ciscoSwitchUsageMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchUsageMIBCompliance.setDescription("The compliance statement for the switch usage statistics group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-USAGE-MIB",
    **{"ciscoSwitchUsageMIB": ciscoSwitchUsageMIB,
       "ciscoSwitchUsageMIBObjects": ciscoSwitchUsageMIBObjects,
       "ciscoSwitchUsageStats": ciscoSwitchUsageStats,
       "cswitchUsageStatTable": cswitchUsageStatTable,
       "cswitchUsageStatEntry": cswitchUsageStatEntry,
       "cswitchUsageByIngrsIntfPkts": cswitchUsageByIngrsIntfPkts,
       "cswitchUsageByIngrsIntfHCPkts": cswitchUsageByIngrsIntfHCPkts,
       "cswitchUsageByIngrsIntfOctets": cswitchUsageByIngrsIntfOctets,
       "cswitchUsageByIngrsIntfHCOctets": cswitchUsageByIngrsIntfHCOctets,
       "ciscoSwitchUsageMIBNotifyPrefix": ciscoSwitchUsageMIBNotifyPrefix,
       "ciscoSwitchUsageMIBNotifications": ciscoSwitchUsageMIBNotifications,
       "ciscoSwitchUsageMIBConformance": ciscoSwitchUsageMIBConformance,
       "ciscoSwitchUsageMIBCompliances": ciscoSwitchUsageMIBCompliances,
       "ciscoSwitchUsageMIBCompliance": ciscoSwitchUsageMIBCompliance,
       "ciscoSwitchUsageMIBGroups": ciscoSwitchUsageMIBGroups,
       "ciscoSwitchUsageMIBGroup": ciscoSwitchUsageMIBGroup}
)
