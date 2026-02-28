# SNMP MIB module (CISCO-ETHERLIKE-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ETHERLIKE-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:55 2026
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

(dot3StatsIndex,) = mibBuilder.importSymbols(
    "EtherLike-MIB",
    "dot3StatsIndex")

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

ciscoEtherExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645)
)
if mibBuilder.loadTexts:
    ciscoEtherExtMIB.setRevisions(
        ("2010-06-04 00:00",
         "2008-10-15 00:00",
         "2008-01-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEtherExtMIB.setLastUpdated("201006040000Z")
if mibBuilder.loadTexts:
    ciscoEtherExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEtherExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEtherExtMIB.setDescription("The MIB module to describe generic objects for ethernet-like network interfaces. This MIB provides ethernet-like network interfaces information that are either excluded by EtherLike-MIB or specific to Cisco products.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoEtherExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEtherExtMIBNotifs = _CiscoEtherExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 0)
)
_CiscoEtherExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEtherExtMIBObjects = _CiscoEtherExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1)
)
_CeeDot3PauseExt_ObjectIdentity = ObjectIdentity
ceeDot3PauseExt = _CeeDot3PauseExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 1)
)
_CeeDot3PauseExtTable_Object = MibTable
ceeDot3PauseExtTable = _CeeDot3PauseExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ceeDot3PauseExtTable.setStatus("current")
if mibBuilder.loadTexts:
    ceeDot3PauseExtTable.setDescription("A list of additional descriptive and status information about the MAC Control PAUSE function on the ethernet-like interfaces attached to a particular system, in extension to dot3PauseTable in EtherLike-MIB. There will be one row in this table for each ethernet-like interface in the system which supports the MAC Control PAUSE function.")
_CeeDot3PauseExtEntry_Object = MibTableRow
ceeDot3PauseExtEntry = _CeeDot3PauseExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 1, 1, 1)
)
ceeDot3PauseExtEntry.setIndexNames(
    (0, "EtherLike-MIB", "dot3StatsIndex"),
)
if mibBuilder.loadTexts:
    ceeDot3PauseExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceeDot3PauseExtEntry.setDescription("An entry in the table, containing additional information about the MAC Control PAUSE function on a single ethernet-like interface, in extension to dot3PauseEntry in Etherlike-MIB.")


class _CeeDot3PauseExtAdminMode_Type(Bits):
    """Custom type ceeDot3PauseExtAdminMode based on Bits"""
    namedValues = NamedValues(
        *(("txDesired", 0),
          ("rxDesired", 1))
    )

_CeeDot3PauseExtAdminMode_Type.__name__ = "Bits"
_CeeDot3PauseExtAdminMode_Object = MibTableColumn
ceeDot3PauseExtAdminMode = _CeeDot3PauseExtAdminMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 1, 1, 1, 1),
    _CeeDot3PauseExtAdminMode_Type()
)
ceeDot3PauseExtAdminMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceeDot3PauseExtAdminMode.setStatus("current")
if mibBuilder.loadTexts:
    ceeDot3PauseExtAdminMode.setDescription("Indicates preference to send or process pause frames on this interface. txDesired(0) - indicates preference to send pause frames, but autonegotiates flow control. This bit can only be turned on when the corresponding instance of dot3PauseAdminMode has the value of 'enabledXmit' or 'enabledXmitAndRcv'. rxDesired(1) - indicates preference to process pause frames, but autonegotiates flow control. This bit can only be turned on when the corresponding instance of dot3PauseAdminMode has the value of 'enabledRcv' or 'enabledXmitAndRcv'.")


class _CeeDot3PauseExtOperMode_Type(Bits):
    """Custom type ceeDot3PauseExtOperMode based on Bits"""
    namedValues = NamedValues(
        *(("txDisagree", 0),
          ("rxDisagree", 1),
          ("txDesired", 2),
          ("rxDesired", 3))
    )

_CeeDot3PauseExtOperMode_Type.__name__ = "Bits"
_CeeDot3PauseExtOperMode_Object = MibTableColumn
ceeDot3PauseExtOperMode = _CeeDot3PauseExtOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 1, 1, 1, 2),
    _CeeDot3PauseExtOperMode_Type()
)
ceeDot3PauseExtOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceeDot3PauseExtOperMode.setStatus("current")
if mibBuilder.loadTexts:
    ceeDot3PauseExtOperMode.setDescription("Provides additional information about the flow control operational status on this interface. txDisagree(0) - the transmit pause function on this interface is disabled due to disagreement from the far end on negotiation. rxDisagree(1) - the receive pause function on this interface is disabled due to disagreement from the far end on negotiation. txDesired(2) - the transmit pause function on this interface is desired. rxDesired(3) - the receive pause function on this interface is desired.")
_CeeSubIf_ObjectIdentity = ObjectIdentity
ceeSubIf = _CeeSubIf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 2)
)
_CeeSubInterfaceTable_Object = MibTable
ceeSubInterfaceTable = _CeeSubInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ceeSubInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ceeSubInterfaceTable.setDescription("This table provides the subinterface related information associated to the Ethernet-like interfaces. The subinterface is a division of one physical interface into multiple logical interfaces. As an example of what a typical subinterface setup might look like on a device, a single Ethernet port such as GigabitEthernet0/0 would be subdivided into Gi0/0.1, Gi0/0.2, Gi0/0.3 and so on, each one performing as if it were a separate interface.")
_CeeSubInterfaceEntry_Object = MibTableRow
ceeSubInterfaceEntry = _CeeSubInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 2, 1, 1)
)
ceeSubInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ceeSubInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceeSubInterfaceEntry.setDescription("This table contains a row for each Ethernet-like interface by it's ifTable ifIndex in the system, which supports the sub-interface. An entry is created by an agent, when it detects a Ethernet-like interface is created in ifTable and it can support sub-interface. An entry is deleted by an agent, when the ifTable entry associated to the Ethernet-like interface is deleted. Typically, when the card is removed from the device.")


class _CeeSubInterfaceCount_Type(Unsigned32):
    """Custom type ceeSubInterfaceCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CeeSubInterfaceCount_Type.__name__ = "Unsigned32"
_CeeSubInterfaceCount_Object = MibTableColumn
ceeSubInterfaceCount = _CeeSubInterfaceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 1, 2, 1, 1, 1),
    _CeeSubInterfaceCount_Type()
)
ceeSubInterfaceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceeSubInterfaceCount.setStatus("current")
if mibBuilder.loadTexts:
    ceeSubInterfaceCount.setUnits("subifs")
if mibBuilder.loadTexts:
    ceeSubInterfaceCount.setDescription("This object represents the number of subinterfaces created on a Ethernet-like interface.")
_CiscoEtherExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoEtherExtMIBConform = _CiscoEtherExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2)
)
_CeeEtherExtMIBCompliances_ObjectIdentity = ObjectIdentity
ceeEtherExtMIBCompliances = _CeeEtherExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2, 1)
)
_CeeEtherExtMIBGroups_ObjectIdentity = ObjectIdentity
ceeEtherExtMIBGroups = _CeeEtherExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2, 2)
)

# Managed Objects groups

ciscoEtherExtPauseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2, 2, 1)
)
ciscoEtherExtPauseGroup.setObjects(
      *(("CISCO-ETHERLIKE-EXT-MIB", "ceeDot3PauseExtAdminMode"),
        ("CISCO-ETHERLIKE-EXT-MIB", "ceeDot3PauseExtOperMode"))
)
if mibBuilder.loadTexts:
    ciscoEtherExtPauseGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEtherExtPauseGroup.setDescription("A collection of objects providing the additional information for the control of the MAC Control PAUSE function on ethernet-like network interfaces.")

ciscoEtherExtSubIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2, 2, 2)
)
ciscoEtherExtSubIfGroup.setObjects(
    ("CISCO-ETHERLIKE-EXT-MIB", "ceeSubInterfaceCount")
)
if mibBuilder.loadTexts:
    ciscoEtherExtSubIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEtherExtSubIfGroup.setDescription("A collection of objects providing the Ethernet-like subinterface information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ceeEtherExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2, 1, 1)
)
ceeEtherExtMIBCompliance.setObjects(
    ("CISCO-ETHERLIKE-EXT-MIB", "ciscoEtherExtPauseGroup")
)
if mibBuilder.loadTexts:
    ceeEtherExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ceeEtherExtMIBCompliance.setDescription("The compliance statement for CISCO-ETHERLIKE-EXT-MIB.")

ceeEtherExtMIBComplianceR01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 645, 2, 1, 2)
)
ceeEtherExtMIBComplianceR01.setObjects(
      *(("CISCO-ETHERLIKE-EXT-MIB", "ciscoEtherExtPauseGroup"),
        ("CISCO-ETHERLIKE-EXT-MIB", "ciscoEtherExtSubIfGroup"))
)
if mibBuilder.loadTexts:
    ceeEtherExtMIBComplianceR01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceeEtherExtMIBComplianceR01.setDescription("The compliance statement for CISCO-ETHERLIKE-EXT-MIB. This deprecates ceeEtherExtMIBCompliance.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ETHERLIKE-EXT-MIB",
    **{"ciscoEtherExtMIB": ciscoEtherExtMIB,
       "ciscoEtherExtMIBNotifs": ciscoEtherExtMIBNotifs,
       "ciscoEtherExtMIBObjects": ciscoEtherExtMIBObjects,
       "ceeDot3PauseExt": ceeDot3PauseExt,
       "ceeDot3PauseExtTable": ceeDot3PauseExtTable,
       "ceeDot3PauseExtEntry": ceeDot3PauseExtEntry,
       "ceeDot3PauseExtAdminMode": ceeDot3PauseExtAdminMode,
       "ceeDot3PauseExtOperMode": ceeDot3PauseExtOperMode,
       "ceeSubIf": ceeSubIf,
       "ceeSubInterfaceTable": ceeSubInterfaceTable,
       "ceeSubInterfaceEntry": ceeSubInterfaceEntry,
       "ceeSubInterfaceCount": ceeSubInterfaceCount,
       "ciscoEtherExtMIBConform": ciscoEtherExtMIBConform,
       "ceeEtherExtMIBCompliances": ceeEtherExtMIBCompliances,
       "ceeEtherExtMIBCompliance": ceeEtherExtMIBCompliance,
       "ceeEtherExtMIBComplianceR01": ceeEtherExtMIBComplianceR01,
       "ceeEtherExtMIBGroups": ceeEtherExtMIBGroups,
       "ciscoEtherExtPauseGroup": ciscoEtherExtPauseGroup,
       "ciscoEtherExtSubIfGroup": ciscoEtherExtSubIfGroup}
)
