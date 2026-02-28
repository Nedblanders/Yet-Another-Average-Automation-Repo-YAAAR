# SNMP MIB module (CISCO-MRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:15 2026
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

ciscoMrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 850)
)
if mibBuilder.loadTexts:
    ciscoMrpMIB.setRevisions(
        ("2017-09-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMrpMIB.setLastUpdated("201709120000Z")
if mibBuilder.loadTexts:
    ciscoMrpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMrpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMrpMIB.setDescription("The CISCO-MRP-MIB is used to monitor the Media Redundancy Protocol (MRP) domains and notifying their state change. MRP is a recovery protocol based on a ring topology, and the redundant interconnection of MRP rings/domains.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoMrpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoMrpMIBNotifs = _CiscoMrpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 0)
)
_CiscoMrpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMrpMIBObjects = _CiscoMrpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1)
)
_CiscoMrpDomainTable_Object = MibTable
ciscoMrpDomainTable = _CiscoMrpDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoMrpDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpDomainTable.setDescription("Every entry in this table contains information about a Media Redundancy Protocol (MRP) domain.")
_CiscoMrpDomainEntry_Object = MibTableRow
ciscoMrpDomainEntry = _CiscoMrpDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1, 1, 1)
)
ciscoMrpDomainEntry.setIndexNames(
    (0, "CISCO-MRP-MIB", "ciscoMrpDomainIndex"),
)
if mibBuilder.loadTexts:
    ciscoMrpDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpDomainEntry.setDescription("An entry in the mrpDomainTable.")
_CiscoMrpDomainIndex_Type = Unsigned32
_CiscoMrpDomainIndex_Object = MibTableColumn
ciscoMrpDomainIndex = _CiscoMrpDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1, 1, 1, 1),
    _CiscoMrpDomainIndex_Type()
)
ciscoMrpDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMrpDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpDomainIndex.setDescription("The index of the entry")


class _CiscoMrpDomainID_Type(OctetString):
    """Custom type ciscoMrpDomainID based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_CiscoMrpDomainID_Type.__name__ = "OctetString"
_CiscoMrpDomainID_Object = MibTableColumn
ciscoMrpDomainID = _CiscoMrpDomainID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1, 1, 1, 2),
    _CiscoMrpDomainID_Type()
)
ciscoMrpDomainID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMrpDomainID.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpDomainID.setDescription("Universally unique identifier belongs to the MRP domain which represents a ring. The IEC 61158-5-10 defines the structure of the UUID as a data type numeric identifier 1025.")
_CiscoMrpDomainName_Type = DisplayString
_CiscoMrpDomainName_Object = MibTableColumn
ciscoMrpDomainName = _CiscoMrpDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1, 1, 1, 3),
    _CiscoMrpDomainName_Type()
)
ciscoMrpDomainName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMrpDomainName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpDomainName.setDescription("A logical name for the MRP domain to ease the management of MRP domains.")


class _CiscoMrpDomainState_Type(Unsigned32):
    """Custom type ciscoMrpDomainState based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2),
    )


_CiscoMrpDomainState_Type.__name__ = "Unsigned32"
_CiscoMrpDomainState_Object = MibTableColumn
ciscoMrpDomainState = _CiscoMrpDomainState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 1, 1, 1, 4),
    _CiscoMrpDomainState_Type()
)
ciscoMrpDomainState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMrpDomainState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpDomainState.setDescription("Operational status of the MRP entity. undefined(0) Value is not valid. All higher bits are invalid and shall be reset. ringOpen(1) MRP ring redundancy lost. All higher bits are invalid and shall be reset. ringclose(2) MRP ring redundancy achieved. All higher bits are invalid and shall be reset.")
_CiscoMrpMIBConform_ObjectIdentity = ObjectIdentity
ciscoMrpMIBConform = _CiscoMrpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 2)
)
_CiscoMrpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoMrpMIBCompliances = _CiscoMrpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 2, 1)
)
_CiscoMrpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoMrpMIBGroups = _CiscoMrpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 2, 2)
)

# Managed Objects groups

ciscoMrpMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 2, 2, 1)
)
ciscoMrpMIBMainObjectGroup.setObjects(
      *(("CISCO-MRP-MIB", "ciscoMrpDomainID"),
        ("CISCO-MRP-MIB", "ciscoMrpDomainName"),
        ("CISCO-MRP-MIB", "ciscoMrpDomainState"))
)
if mibBuilder.loadTexts:
    ciscoMrpMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMrpMIBMainObjectGroup.setDescription("A collection of objects required for monitoring of MRP domain.")


# Notification objects

ciscoMrpRingOpen = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 0, 1)
)
ciscoMrpRingOpen.setObjects(
      *(("CISCO-MRP-MIB", "ciscoMrpDomainID"),
        ("CISCO-MRP-MIB", "ciscoMrpDomainName"),
        ("CISCO-MRP-MIB", "ciscoMrpDomainState"))
)
if mibBuilder.loadTexts:
    ciscoMrpRingOpen.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMrpRingOpen.setDescription("A ciscoMrpRingOpen trap signifies that a specific MRP ring is open.")


# Notifications groups

ciscoMrpMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 2, 2, 2)
)
ciscoMrpMIBNotificationGroup.setObjects(
    ("CISCO-MRP-MIB", "ciscoMrpRingOpen")
)
if mibBuilder.loadTexts:
    ciscoMrpMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMrpMIBNotificationGroup.setDescription("A notification which indicates specific ring open.")


# Agent capabilities


# Module compliance

ciscoMrpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 850, 2, 1, 1)
)
ciscoMrpMIBCompliance.setObjects(
      *(("CISCO-MRP-MIB", "ciscoMrpMIBMainObjectGroup"),
        ("CISCO-MRP-MIB", "ciscoMrpMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoMrpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMrpMIBCompliance.setDescription("Cisco MRP MIB compliance object.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MRP-MIB",
    **{"ciscoMrpMIB": ciscoMrpMIB,
       "ciscoMrpMIBNotifs": ciscoMrpMIBNotifs,
       "ciscoMrpRingOpen": ciscoMrpRingOpen,
       "ciscoMrpMIBObjects": ciscoMrpMIBObjects,
       "ciscoMrpDomainTable": ciscoMrpDomainTable,
       "ciscoMrpDomainEntry": ciscoMrpDomainEntry,
       "ciscoMrpDomainIndex": ciscoMrpDomainIndex,
       "ciscoMrpDomainID": ciscoMrpDomainID,
       "ciscoMrpDomainName": ciscoMrpDomainName,
       "ciscoMrpDomainState": ciscoMrpDomainState,
       "ciscoMrpMIBConform": ciscoMrpMIBConform,
       "ciscoMrpMIBCompliances": ciscoMrpMIBCompliances,
       "ciscoMrpMIBCompliance": ciscoMrpMIBCompliance,
       "ciscoMrpMIBGroups": ciscoMrpMIBGroups,
       "ciscoMrpMIBMainObjectGroup": ciscoMrpMIBMainObjectGroup,
       "ciscoMrpMIBNotificationGroup": ciscoMrpMIBNotificationGroup}
)
