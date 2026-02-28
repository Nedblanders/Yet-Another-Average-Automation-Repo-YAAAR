# SNMP MIB module (CISCO-VISM-RSRC-PART-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-RSRC-PART-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:58 2026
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

(vismPort,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "vismPort")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoVismRsrcPartMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 93)
)
if mibBuilder.loadTexts:
    ciscoVismRsrcPartMIB.setRevisions(
        ("2003-12-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVismRsrcPartMIB.setLastUpdated("200312090000Z")
if mibBuilder.loadTexts:
    ciscoVismRsrcPartMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismRsrcPartMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismRsrcPartMIB.setDescription("The MIB module containing Port Resource Partition information for VISM service module. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismPortResPartCnfGrp_ObjectIdentity = ObjectIdentity
vismPortResPartCnfGrp = _VismPortResPartCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2)
)
_VismPortResPartCnfGrpTable_Object = MibTable
vismPortResPartCnfGrpTable = _VismPortResPartCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1)
)
if mibBuilder.loadTexts:
    vismPortResPartCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismPortResPartCnfGrpTable.setDescription("The vismPortResPartCnfGrpTable contains the configuration of port resource partition. Currently this table contains a single row. ")
_VismPortResPartCnfGrpEntry_Object = MibTableRow
vismPortResPartCnfGrpEntry = _VismPortResPartCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1)
)
vismPortResPartCnfGrpEntry.setIndexNames(
    (0, "CISCO-VISM-RSRC-PART-MIB", "vismResPartPortNum"),
    (0, "CISCO-VISM-RSRC-PART-MIB", "vismResPartCtrlrNum"),
)
if mibBuilder.loadTexts:
    vismPortResPartCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismPortResPartCnfGrpEntry.setDescription("An entry for port resource partition. ")


class _VismResPartPortNum_Type(Integer32):
    """Custom type vismResPartPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismResPartPortNum_Type.__name__ = "Integer32"
_VismResPartPortNum_Object = MibTableColumn
vismResPartPortNum = _VismResPartPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 1),
    _VismResPartPortNum_Type()
)
vismResPartPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismResPartPortNum.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartPortNum.setDescription("This is the index to vismPortResPartCnfGrpTable. If PXM1(Processor Switch Module) is used on the shelf this object should be set to 1. For PXM1E this object should be set to 255. ")


class _VismResPartCtrlrNum_Type(Integer32):
    """Custom type vismResPartCtrlrNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("par", 1),
          ("pnni", 2),
          ("tag", 3))
    )


_VismResPartCtrlrNum_Type.__name__ = "Integer32"
_VismResPartCtrlrNum_Object = MibTableColumn
vismResPartCtrlrNum = _VismResPartCtrlrNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 2),
    _VismResPartCtrlrNum_Type()
)
vismResPartCtrlrNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismResPartCtrlrNum.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartCtrlrNum.setDescription("This is index to vismPortResPartCnfGrpTable. ")


class _VismResPartRowStatus_Type(Integer32):
    """Custom type vismResPartRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("del", 2),
          ("mod", 3))
    )


_VismResPartRowStatus_Type.__name__ = "Integer32"
_VismResPartRowStatus_Object = MibTableColumn
vismResPartRowStatus = _VismResPartRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 3),
    _VismResPartRowStatus_Type()
)
vismResPartRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartRowStatus.setDescription("This will 'add', 'delete' or 'modify' the partition. To delete an entry, this object has to be set to 'del'. The resource partition can be deleted only after deleting all the connections Logical Channel Numbers(LCNs). ")


class _VismResPartNumOfLcnAvail_Type(Integer32):
    """Custom type vismResPartNumOfLcnAvail based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 380),
    )


_VismResPartNumOfLcnAvail_Type.__name__ = "Integer32"
_VismResPartNumOfLcnAvail_Object = MibTableColumn
vismResPartNumOfLcnAvail = _VismResPartNumOfLcnAvail_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 4),
    _VismResPartNumOfLcnAvail_Type()
)
vismResPartNumOfLcnAvail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartNumOfLcnAvail.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartNumOfLcnAvail.setDescription("This represents number of LCNs available for this controller and this port. The default value for this object is chosen based on the object vismMode (defined in CISCO-VISM-MODULE-MIB MIB) : ")


class _VismResPartLcnLow_Type(Integer32):
    """Custom type vismResPartLcnLow based on Integer32"""
    defaultValue = 131

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismResPartLcnLow_Type.__name__ = "Integer32"
_VismResPartLcnLow_Object = MibTableColumn
vismResPartLcnLow = _VismResPartLcnLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 5),
    _VismResPartLcnLow_Type()
)
vismResPartLcnLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartLcnLow.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartLcnLow.setDescription("This represents low end of reserved LCN. The LCN identifies the local VCI(Virtual Channel Identifier) value on the VISM when adding a connection. ")


class _VismResPartLcnHigh_Type(Integer32):
    """Custom type vismResPartLcnHigh based on Integer32"""
    defaultValue = 510

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismResPartLcnHigh_Type.__name__ = "Integer32"
_VismResPartLcnHigh_Object = MibTableColumn
vismResPartLcnHigh = _VismResPartLcnHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 6),
    _VismResPartLcnHigh_Type()
)
vismResPartLcnHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartLcnHigh.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartLcnHigh.setDescription("This represents high end of reserved LCN. The LCN identifies the local VCI value on the VISM when adding a connection. ")


class _VismResPartIngrPctBW_Type(Integer32):
    """Custom type vismResPartIngrPctBW based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismResPartIngrPctBW_Type.__name__ = "Integer32"
_VismResPartIngrPctBW_Object = MibTableColumn
vismResPartIngrPctBW = _VismResPartIngrPctBW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 7),
    _VismResPartIngrPctBW_Type()
)
vismResPartIngrPctBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartIngrPctBW.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartIngrPctBW.setDescription("The percentage of total ingress bandwidth reserved. Since we have only one LCN for VoIP(Voice Over IP), the value is 100. ")


class _VismResPartEgrPctBW_Type(Integer32):
    """Custom type vismResPartEgrPctBW based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismResPartEgrPctBW_Type.__name__ = "Integer32"
_VismResPartEgrPctBW_Object = MibTableColumn
vismResPartEgrPctBW = _VismResPartEgrPctBW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 8),
    _VismResPartEgrPctBW_Type()
)
vismResPartEgrPctBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartEgrPctBW.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartEgrPctBW.setDescription("The percentage of total egress bandwidth reserved Since we have only one LCN for VoIP, the value is 100. ")


class _VismResPartCtrlrID_Type(Integer32):
    """Custom type vismResPartCtrlrID based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VismResPartCtrlrID_Type.__name__ = "Integer32"
_VismResPartCtrlrID_Object = MibTableColumn
vismResPartCtrlrID = _VismResPartCtrlrID_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 2, 1, 1, 9),
    _VismResPartCtrlrID_Type()
)
vismResPartCtrlrID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismResPartCtrlrID.setStatus("current")
if mibBuilder.loadTexts:
    vismResPartCtrlrID.setDescription("This is the controller identifier of the PNNI (Private Network to Network Interface) controller. ")
_CiscoVismRsrcPartMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismRsrcPartMIBConformance = _CiscoVismRsrcPartMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 93, 2)
)
_CiscoVismRsrcPartMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismRsrcPartMIBGroups = _CiscoVismRsrcPartMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 93, 2, 1)
)
_CiscoVismRsrcPartMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismRsrcPartMIBCompliances = _CiscoVismRsrcPartMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 93, 2, 2)
)

# Managed Objects groups

ciscoVismRsrcPartGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 93, 2, 1, 1)
)
ciscoVismRsrcPartGroup.setObjects(
      *(("CISCO-VISM-RSRC-PART-MIB", "vismResPartPortNum"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartCtrlrNum"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartRowStatus"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartNumOfLcnAvail"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartLcnLow"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartLcnHigh"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartIngrPctBW"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartEgrPctBW"),
        ("CISCO-VISM-RSRC-PART-MIB", "vismResPartCtrlrID"))
)
if mibBuilder.loadTexts:
    ciscoVismRsrcPartGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismRsrcPartGroup.setDescription("The collection of objects which are used to represent VISM Port Resource Partition configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismRsrcPartCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 93, 2, 2, 1)
)
ciscoVismRsrcPartCompliance.setObjects(
    ("CISCO-VISM-RSRC-PART-MIB", "ciscoVismRsrcPartGroup")
)
if mibBuilder.loadTexts:
    ciscoVismRsrcPartCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismRsrcPartCompliance.setDescription("The compliance statement for objects related to VISM Port Resource Partition configuration.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-RSRC-PART-MIB",
    **{"vismPortResPartCnfGrp": vismPortResPartCnfGrp,
       "vismPortResPartCnfGrpTable": vismPortResPartCnfGrpTable,
       "vismPortResPartCnfGrpEntry": vismPortResPartCnfGrpEntry,
       "vismResPartPortNum": vismResPartPortNum,
       "vismResPartCtrlrNum": vismResPartCtrlrNum,
       "vismResPartRowStatus": vismResPartRowStatus,
       "vismResPartNumOfLcnAvail": vismResPartNumOfLcnAvail,
       "vismResPartLcnLow": vismResPartLcnLow,
       "vismResPartLcnHigh": vismResPartLcnHigh,
       "vismResPartIngrPctBW": vismResPartIngrPctBW,
       "vismResPartEgrPctBW": vismResPartEgrPctBW,
       "vismResPartCtrlrID": vismResPartCtrlrID,
       "ciscoVismRsrcPartMIB": ciscoVismRsrcPartMIB,
       "ciscoVismRsrcPartMIBConformance": ciscoVismRsrcPartMIBConformance,
       "ciscoVismRsrcPartMIBGroups": ciscoVismRsrcPartMIBGroups,
       "ciscoVismRsrcPartGroup": ciscoVismRsrcPartGroup,
       "ciscoVismRsrcPartMIBCompliances": ciscoVismRsrcPartMIBCompliances,
       "ciscoVismRsrcPartCompliance": ciscoVismRsrcPartCompliance}
)
