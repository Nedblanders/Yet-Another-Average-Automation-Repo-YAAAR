# SNMP MIB module (CISCO-STACKMAKER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-STACKMAKER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:50 2026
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

ciscoStackMakerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 59)
)
if mibBuilder.loadTexts:
    ciscoStackMakerMIB.setLastUpdated("9610311200Z")
if mibBuilder.loadTexts:
    ciscoStackMakerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoStackMakerMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-stacks@cisco.com")
if mibBuilder.loadTexts:
    ciscoStackMakerMIB.setDescription("The MIB module for Cisco Systems' StackMaker.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoStackMakerMIBObjects_ObjectIdentity = ObjectIdentity
ciscoStackMakerMIBObjects = _CiscoStackMakerMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1)
)
_CiscoStackMakerConf_ObjectIdentity = ObjectIdentity
ciscoStackMakerConf = _CiscoStackMakerConf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1)
)


class _CsmStackName_Type(DisplayString):
    """Custom type csmStackName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CsmStackName_Type.__name__ = "DisplayString"
_CsmStackName_Object = MibScalar
csmStackName = _CsmStackName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1, 1),
    _CsmStackName_Type()
)
csmStackName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmStackName.setStatus("current")
if mibBuilder.loadTexts:
    csmStackName.setDescription(" A descriptive string used by the network administrator one stack at any given time. If this entry is empty, the device is not a member of a stack. Changing the value of this object will move the device to a different stack. If the value is cleared, the device is no longer a member of any stack.")


class _CsmClearStackTable_Type(Integer32):
    """Custom type csmClearStackTable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("clearTable", 1),
          ("noClearTable", 2))
    )


_CsmClearStackTable_Type.__name__ = "Integer32"
_CsmClearStackTable_Object = MibScalar
csmClearStackTable = _CsmClearStackTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1, 2),
    _CsmClearStackTable_Type()
)
csmClearStackTable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmClearStackTable.setStatus("current")
if mibBuilder.loadTexts:
    csmClearStackTable.setDescription("This object is used to clear the csmStackTable with a single SNMP operation. The application will clear the table and re-write the table to accommodate new or modified table entries. Setting this object to noClearTable has no effect. The agent will always return the value of noClearTable when this object is read.")
_CsmStackTable_Object = MibTable
csmStackTable = _CsmStackTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1, 3)
)
if mibBuilder.loadTexts:
    csmStackTable.setStatus("current")
if mibBuilder.loadTexts:
    csmStackTable.setDescription("The table of IP addresses for the devices which are members of the stack. Individual entries can be added to the table to add devices in the stack either through SNMP Set operations or through the device's command line interface. However, the agent need not support deletion of individual entries, since the table is first cleared before any modifications are made, using the csmClearStackTable object. The agent will return the error badValue if an SNMP Set operation is attempted on an existing row. It is the responsibility of the network administrator to ensure that a device does not belong to more than one stack and to maintain referential integrity across devices. A device will take no action upon the information stored in this table other than to guarantee its persistence over device reboots.")
_CsmStackEntry_Object = MibTableRow
csmStackEntry = _CsmStackEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1, 3, 1)
)
csmStackEntry.setIndexNames(
    (0, "CISCO-STACKMAKER-MIB", "csmStackIndex"),
)
if mibBuilder.loadTexts:
    csmStackEntry.setStatus("current")
if mibBuilder.loadTexts:
    csmStackEntry.setDescription("An entry for each device which is member of the stack.")


class _CsmStackIndex_Type(Integer32):
    """Custom type csmStackIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CsmStackIndex_Type.__name__ = "Integer32"
_CsmStackIndex_Object = MibTableColumn
csmStackIndex = _CsmStackIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1, 3, 1, 1),
    _CsmStackIndex_Type()
)
csmStackIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csmStackIndex.setStatus("current")
if mibBuilder.loadTexts:
    csmStackIndex.setDescription("Index in the StackMaker table. Entries should be consecutive since updating this table is made by first clearing the table and reconfiguring it.")
_CsmStackIpAddress_Type = IpAddress
_CsmStackIpAddress_Object = MibTableColumn
csmStackIpAddress = _CsmStackIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 1, 1, 3, 1, 2),
    _CsmStackIpAddress_Type()
)
csmStackIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csmStackIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    csmStackIpAddress.setDescription("IP Address of a stack member.")
_CiscoStackMakerMIBConformance_ObjectIdentity = ObjectIdentity
ciscoStackMakerMIBConformance = _CiscoStackMakerMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 3)
)
_CiscoStackMakerMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoStackMakerMIBCompliances = _CiscoStackMakerMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 3, 1)
)
_CiscoStackMakerMIBGroups_ObjectIdentity = ObjectIdentity
ciscoStackMakerMIBGroups = _CiscoStackMakerMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 3, 2)
)

# Managed Objects groups

ciscoStackMakerBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 3, 2, 1)
)
ciscoStackMakerBasicGroup.setObjects(
      *(("CISCO-STACKMAKER-MIB", "csmStackName"),
        ("CISCO-STACKMAKER-MIB", "csmClearStackTable"),
        ("CISCO-STACKMAKER-MIB", "csmStackIpAddress"))
)
if mibBuilder.loadTexts:
    ciscoStackMakerBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoStackMakerBasicGroup.setDescription("A collection of objects providing identification for a Cisco Systems' entity which implements the StackMaker MIB.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoStackMakerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 59, 3, 1, 1)
)
ciscoStackMakerMIBCompliance.setObjects(
    ("CISCO-STACKMAKER-MIB", "ciscoStackMakerBasicGroup")
)
if mibBuilder.loadTexts:
    ciscoStackMakerMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoStackMakerMIBCompliance.setDescription("The compliance statement for Cisco Systems entities which implement the StackMaker model. Every Cisco stackable device must implement the StackMaker MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-STACKMAKER-MIB",
    **{"ciscoStackMakerMIB": ciscoStackMakerMIB,
       "ciscoStackMakerMIBObjects": ciscoStackMakerMIBObjects,
       "ciscoStackMakerConf": ciscoStackMakerConf,
       "csmStackName": csmStackName,
       "csmClearStackTable": csmClearStackTable,
       "csmStackTable": csmStackTable,
       "csmStackEntry": csmStackEntry,
       "csmStackIndex": csmStackIndex,
       "csmStackIpAddress": csmStackIpAddress,
       "ciscoStackMakerMIBConformance": ciscoStackMakerMIBConformance,
       "ciscoStackMakerMIBCompliances": ciscoStackMakerMIBCompliances,
       "ciscoStackMakerMIBCompliance": ciscoStackMakerMIBCompliance,
       "ciscoStackMakerMIBGroups": ciscoStackMakerMIBGroups,
       "ciscoStackMakerBasicGroup": ciscoStackMakerBasicGroup}
)
