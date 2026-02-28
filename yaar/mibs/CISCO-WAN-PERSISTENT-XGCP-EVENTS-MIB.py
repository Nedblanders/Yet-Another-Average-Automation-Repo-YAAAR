# SNMP MIB module (CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:15 2026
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

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanPersistentXgcpEventsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 18)
)
if mibBuilder.loadTexts:
    ciscoWanPersistentXgcpEventsMIB.setRevisions(
        ("2003-10-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanPersistentXgcpEventsMIB.setLastUpdated("200310200000Z")
if mibBuilder.loadTexts:
    ciscoWanPersistentXgcpEventsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanPersistentXgcpEventsMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanPersistentXgcpEventsMIB.setDescription("The MIB module for managing CA(Call Agent) events. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanPersistentXgcpEventsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanPersistentXgcpEventsMIBObjects = _CiscoWanPersistentXgcpEventsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1)
)
_PersistentXgcpEvents_ObjectIdentity = ObjectIdentity
persistentXgcpEvents = _PersistentXgcpEvents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1, 1)
)
_PersistentXgcpEventsTable_Object = MibTable
persistentXgcpEventsTable = _PersistentXgcpEventsTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1, 1, 1)
)
if mibBuilder.loadTexts:
    persistentXgcpEventsTable.setStatus("current")
if mibBuilder.loadTexts:
    persistentXgcpEventsTable.setDescription("The persistentXgcpEventsTable contains configuration information about xGCP events which involve a persistent notification request. ")
_PersistentXgcpEventsEntry_Object = MibTableRow
persistentXgcpEventsEntry = _PersistentXgcpEventsEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1, 1, 1, 1)
)
persistentXgcpEventsEntry.setIndexNames(
    (0, "CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB", "persistentXgcpEventNum"),
)
if mibBuilder.loadTexts:
    persistentXgcpEventsEntry.setStatus("current")
if mibBuilder.loadTexts:
    persistentXgcpEventsEntry.setDescription("An entry in the persistentXgcpEventsTable. Each entry consists of persistentXgcpEventNum - Index to the persistentXgcpEventsTable. persistentXgcpEventName - Name of the xGCP event that needs persistent notification to the call agent for example 't/hd'. persistentXgcpEventRowStatus -This indicates whether an xGCP event is added in this entry or not. This table is not created implicitly. The user can add xGCP event or delete an xGCP event. ")


class _PersistentXgcpEventNum_Type(Integer32):
    """Custom type persistentXgcpEventNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_PersistentXgcpEventNum_Type.__name__ = "Integer32"
_PersistentXgcpEventNum_Object = MibTableColumn
persistentXgcpEventNum = _PersistentXgcpEventNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1, 1, 1, 1, 1),
    _PersistentXgcpEventNum_Type()
)
persistentXgcpEventNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    persistentXgcpEventNum.setStatus("current")
if mibBuilder.loadTexts:
    persistentXgcpEventNum.setDescription("This object is a index to persistentXgcpEventsTable. ")


class _PersistentXgcpEventName_Type(SnmpAdminString):
    """Custom type persistentXgcpEventName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_PersistentXgcpEventName_Type.__name__ = "SnmpAdminString"
_PersistentXgcpEventName_Object = MibTableColumn
persistentXgcpEventName = _PersistentXgcpEventName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1, 1, 1, 1, 2),
    _PersistentXgcpEventName_Type()
)
persistentXgcpEventName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    persistentXgcpEventName.setStatus("current")
if mibBuilder.loadTexts:
    persistentXgcpEventName.setDescription("This object holds the name of the event for example 't/hd' or 't/hu'. ")
_PersistentXgcpEventRowStatus_Type = RowStatus
_PersistentXgcpEventRowStatus_Object = MibTableColumn
persistentXgcpEventRowStatus = _PersistentXgcpEventRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 1, 1, 1, 1, 3),
    _PersistentXgcpEventRowStatus_Type()
)
persistentXgcpEventRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    persistentXgcpEventRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    persistentXgcpEventRowStatus.setDescription("This object allows to add or delete an entry. Modifying an entry is not allowed. An entry may be created using the 'createAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent. An entry may be deleted by setting the RowStatus to 'destroy'. Other options such as `CreateAndWait', 'notInService', 'notReady' will not be used. For creating an entry the persistentXgcpEventNum and persistentXgcpEventName must be provided. This object tells call control whether or not a particular xGCP event is added or not, based on this the call control module will decide whether or not to notify (NTFY) call agent when a particular xGCP event is received, without waiting for CA to request for that event. ")
_PersistentXgcpEventsMIBConformance_ObjectIdentity = ObjectIdentity
persistentXgcpEventsMIBConformance = _PersistentXgcpEventsMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 2)
)
_PersistentXgcpEventsMIBCompliances_ObjectIdentity = ObjectIdentity
persistentXgcpEventsMIBCompliances = _PersistentXgcpEventsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 2, 1)
)
_PersistentXgcpEventsMIBGroups_ObjectIdentity = ObjectIdentity
persistentXgcpEventsMIBGroups = _PersistentXgcpEventsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 2, 2)
)

# Managed Objects groups

persistentXgcpEventsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 2, 2, 1)
)
persistentXgcpEventsMIBGroup.setObjects(
      *(("CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB", "persistentXgcpEventName"),
        ("CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB", "persistentXgcpEventRowStatus"))
)
if mibBuilder.loadTexts:
    persistentXgcpEventsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    persistentXgcpEventsMIBGroup.setDescription("This group contains objects related to configuration of persistent xGCP events. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

persistentXgcpEventsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 18, 2, 1, 1)
)
persistentXgcpEventsMIBCompliance.setObjects(
    ("CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB", "persistentXgcpEventsMIBGroup")
)
if mibBuilder.loadTexts:
    persistentXgcpEventsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    persistentXgcpEventsMIBCompliance.setDescription(" The complaince statement for persistent Xgcp events which implement persistentXgcpEvents MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-PERSISTENT-XGCP-EVENTS-MIB",
    **{"ciscoWanPersistentXgcpEventsMIB": ciscoWanPersistentXgcpEventsMIB,
       "ciscoWanPersistentXgcpEventsMIBObjects": ciscoWanPersistentXgcpEventsMIBObjects,
       "persistentXgcpEvents": persistentXgcpEvents,
       "persistentXgcpEventsTable": persistentXgcpEventsTable,
       "persistentXgcpEventsEntry": persistentXgcpEventsEntry,
       "persistentXgcpEventNum": persistentXgcpEventNum,
       "persistentXgcpEventName": persistentXgcpEventName,
       "persistentXgcpEventRowStatus": persistentXgcpEventRowStatus,
       "persistentXgcpEventsMIBConformance": persistentXgcpEventsMIBConformance,
       "persistentXgcpEventsMIBCompliances": persistentXgcpEventsMIBCompliances,
       "persistentXgcpEventsMIBCompliance": persistentXgcpEventsMIBCompliance,
       "persistentXgcpEventsMIBGroups": persistentXgcpEventsMIBGroups,
       "persistentXgcpEventsMIBGroup": persistentXgcpEventsMIBGroup}
)
