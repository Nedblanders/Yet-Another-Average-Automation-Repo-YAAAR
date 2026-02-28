# SNMP MIB module (CISCO-DS0-CROSS-CONNECT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS0-CROSS-CONNECT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:23 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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

ciscoDs0CrossConnectMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999)
)
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIB.setRevisions(
        ("2003-03-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIB.setLastUpdated("200303050000Z")
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIB.setDescription("The MIB for Ds0 cross connection. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDs0CrossConnectMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDs0CrossConnectMIBNotifs = _CiscoDs0CrossConnectMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 0)
)
_CiscoDs0CrossConnectMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDs0CrossConnectMIBObjects = _CiscoDs0CrossConnectMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1)
)
_CDs0CrossConnectConfig_ObjectIdentity = ObjectIdentity
cDs0CrossConnectConfig = _CDs0CrossConnectConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1)
)
_Cds0CrossConnectConfigTable_Object = MibTable
cds0CrossConnectConfigTable = _Cds0CrossConnectConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cds0CrossConnectConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cds0CrossConnectConfigTable.setDescription("This table is used to establish a DS0 cross connection. A DS0 cross connect is established by binding a unique DS0 group containing one or more DS0s of a single Ds1 interface to another unique DS0 group containing one or more DS0s of a single DS1 interface. ")
_Cds0CrossConnectConfigEntry_Object = MibTableRow
cds0CrossConnectConfigEntry = _Cds0CrossConnectConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1)
)
cds0CrossConnectConfigEntry.setIndexNames(
    (0, "CISCO-DS0-CROSS-CONNECT-MIB", "cds0Endpt1Ds1"),
    (0, "CISCO-DS0-CROSS-CONNECT-MIB", "cds0Endpt1Ds0Group"),
)
if mibBuilder.loadTexts:
    cds0CrossConnectConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cds0CrossConnectConfigEntry.setDescription("An entry in cds0CrossConnectConfigTable table represents a DS0 cross connection. The two end point of the connection are: end point 1: cds0Endpt1Ds1 cds0Endpt1Ds0Group end point 2: cds0Endpt2Ds1 cds0Endpt2Ds0Group The end points of this connection should be entries of ccasGrpCfgTable and 'ccasGrpCfgServiceType' of of the entries should be 'tdmxconn'. The ccasGrpCfgTable is defined in CISCO-CAS-IF-MIB. ")
_Cds0Endpt1Ds1_Type = InterfaceIndex
_Cds0Endpt1Ds1_Object = MibTableColumn
cds0Endpt1Ds1 = _Cds0Endpt1Ds1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 1),
    _Cds0Endpt1Ds1_Type()
)
cds0Endpt1Ds1.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cds0Endpt1Ds1.setStatus("current")
if mibBuilder.loadTexts:
    cds0Endpt1Ds1.setDescription("The value of this object equals to the 'ifIndex' of a Ds1 interface. This Ds1 interface is used as the first end point of the Ds0 connection. ")


class _Cds0Endpt1Ds0Group_Type(Unsigned32):
    """Custom type cds0Endpt1Ds0Group based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_Cds0Endpt1Ds0Group_Type.__name__ = "Unsigned32"
_Cds0Endpt1Ds0Group_Object = MibTableColumn
cds0Endpt1Ds0Group = _Cds0Endpt1Ds0Group_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 2),
    _Cds0Endpt1Ds0Group_Type()
)
cds0Endpt1Ds0Group.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cds0Endpt1Ds0Group.setStatus("current")
if mibBuilder.loadTexts:
    cds0Endpt1Ds0Group.setDescription("The value of this object identifies a Ds0 group which contains one of more Ds0(s) within the Ds1 interface represented by 'cDs0Endpt1Ds1'. This Ds0 group is used as the first end point of the Ds0 connection. ")
_Cds0Endpt2Ds1_Type = InterfaceIndex
_Cds0Endpt2Ds1_Object = MibTableColumn
cds0Endpt2Ds1 = _Cds0Endpt2Ds1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 3),
    _Cds0Endpt2Ds1_Type()
)
cds0Endpt2Ds1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cds0Endpt2Ds1.setStatus("current")
if mibBuilder.loadTexts:
    cds0Endpt2Ds1.setDescription("The value of this object equals to the 'ifIndex' of a Ds1 interface. This Ds1 interface is used as the second end point of the Ds0 connection. ")


class _Cds0Endpt2Ds0Group_Type(Unsigned32):
    """Custom type cds0Endpt2Ds0Group based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_Cds0Endpt2Ds0Group_Type.__name__ = "Unsigned32"
_Cds0Endpt2Ds0Group_Object = MibTableColumn
cds0Endpt2Ds0Group = _Cds0Endpt2Ds0Group_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 4),
    _Cds0Endpt2Ds0Group_Type()
)
cds0Endpt2Ds0Group.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cds0Endpt2Ds0Group.setStatus("current")
if mibBuilder.loadTexts:
    cds0Endpt2Ds0Group.setDescription("The value of this object identifies a Ds0 group which contains one of more Ds0(s) within the Ds1 interface represented by 'cDs0Endpt2Ds1'. This Ds0 group is used as the second end point of the Ds0 connection. ")
_Cds0ConnRowStatus_Type = RowStatus
_Cds0ConnRowStatus_Object = MibTableColumn
cds0ConnRowStatus = _Cds0ConnRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 5),
    _Cds0ConnRowStatus_Type()
)
cds0ConnRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cds0ConnRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cds0ConnRowStatus.setDescription("This object is used to create or delete an entry. The mandatory objects for creating an entry in this table: 'cds0Endpt2Ds1' 'cds0Endpt2Ds0Group' The following objects are not allowed to be modified after the entry to be added: 'cds0Endpt2Ds1' 'cds0Endpt2Ds0Group' ")
_CiscoDs0CrossConnectMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDs0CrossConnectMIBConformance = _CiscoDs0CrossConnectMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2)
)
_CiscoDs0CrossConnectMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDs0CrossConnectMIBCompliances = _CiscoDs0CrossConnectMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1)
)
_CiscoDs0CrossConnectMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDs0CrossConnectMIBGroups = _CiscoDs0CrossConnectMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2)
)

# Managed Objects groups

cDs0CrossConnectConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 1)
)
cDs0CrossConnectConfigGroup.setObjects(
      *(("CISCO-DS0-CROSS-CONNECT-MIB", "cds0Endpt2Ds1"),
        ("CISCO-DS0-CROSS-CONNECT-MIB", "cds0Endpt2Ds0Group"),
        ("CISCO-DS0-CROSS-CONNECT-MIB", "cds0ConnRowStatus"))
)
if mibBuilder.loadTexts:
    cDs0CrossConnectConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cDs0CrossConnectConfigGroup.setDescription("A collection of objects for general configuration of Ds0 cross connection.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDs0CrossConnectMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1, 1)
)
ciscoDs0CrossConnectMIBCompliance.setObjects(
    ("CISCO-DS0-CROSS-CONNECT-MIB", "cDs0CrossConnectConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs0CrossConnectMIBCompliance.setDescription("The compliance statement for Cisco agents which implement the CISCO-DSO-CROSS-CONNECT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS0-CROSS-CONNECT-MIB",
    **{"ciscoDs0CrossConnectMIB": ciscoDs0CrossConnectMIB,
       "ciscoDs0CrossConnectMIBNotifs": ciscoDs0CrossConnectMIBNotifs,
       "ciscoDs0CrossConnectMIBObjects": ciscoDs0CrossConnectMIBObjects,
       "cDs0CrossConnectConfig": cDs0CrossConnectConfig,
       "cds0CrossConnectConfigTable": cds0CrossConnectConfigTable,
       "cds0CrossConnectConfigEntry": cds0CrossConnectConfigEntry,
       "cds0Endpt1Ds1": cds0Endpt1Ds1,
       "cds0Endpt1Ds0Group": cds0Endpt1Ds0Group,
       "cds0Endpt2Ds1": cds0Endpt2Ds1,
       "cds0Endpt2Ds0Group": cds0Endpt2Ds0Group,
       "cds0ConnRowStatus": cds0ConnRowStatus,
       "ciscoDs0CrossConnectMIBConformance": ciscoDs0CrossConnectMIBConformance,
       "ciscoDs0CrossConnectMIBCompliances": ciscoDs0CrossConnectMIBCompliances,
       "ciscoDs0CrossConnectMIBCompliance": ciscoDs0CrossConnectMIBCompliance,
       "ciscoDs0CrossConnectMIBGroups": ciscoDs0CrossConnectMIBGroups,
       "cDs0CrossConnectConfigGroup": cDs0CrossConnectConfigGroup}
)
