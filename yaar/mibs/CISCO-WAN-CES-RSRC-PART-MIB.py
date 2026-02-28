# SNMP MIB module (CISCO-WAN-CES-RSRC-PART-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-CES-RSRC-PART-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:11 2026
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

(cesmPort,) = mibBuilder.importSymbols(
    "CISCO-WAN-CES-PORT-MIB",
    "cesmPort")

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

ciscoWanCesRsrcPartMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 41)
)
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartMIB.setRevisions(
        ("2002-09-03 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartMIB.setLastUpdated("200209030000Z")
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartMIB.setDescription("The mib module to configure the resource partition on Circuit Emulation Service(CES) ports. This is applicable for service modules providing the Circuit Emulation Services.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CesmPortCnfResPartGrp_ObjectIdentity = ObjectIdentity
cesmPortCnfResPartGrp = _CesmPortCnfResPartGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2)
)
_CesmPortCnfResPartGrpTable_Object = MibTable
cesmPortCnfResPartGrpTable = _CesmPortCnfResPartGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cesmPortCnfResPartGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cesmPortCnfResPartGrpTable.setDescription("This table is for configuring the resource partition parameters. ")
_CesmPortCnfResPartGrpEntry_Object = MibTableRow
cesmPortCnfResPartGrpEntry = _CesmPortCnfResPartGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1)
)
cesmPortCnfResPartGrpEntry.setIndexNames(
    (0, "CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartPortNum"),
    (0, "CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartCtrlrNum"),
)
if mibBuilder.loadTexts:
    cesmPortCnfResPartGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesmPortCnfResPartGrpEntry.setDescription("An entry for a resource partition. A resource partition have to be created before connections can be added to the logical ports.")


class _CesmResPartPortNum_Type(Integer32):
    """Custom type cesmResPartPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CesmResPartPortNum_Type.__name__ = "Integer32"
_CesmResPartPortNum_Object = MibTableColumn
cesmResPartPortNum = _CesmResPartPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 1),
    _CesmResPartPortNum_Type()
)
cesmResPartPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesmResPartPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartPortNum.setDescription("The value of this object identifies the CES port. The value of this object must be same as the value of 'cesPortNum' from cesmPortCnfGrpTable.")


class _CesmResPartCtrlrNum_Type(Integer32):
    """Custom type cesmResPartCtrlrNum based on Integer32"""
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


_CesmResPartCtrlrNum_Type.__name__ = "Integer32"
_CesmResPartCtrlrNum_Object = MibTableColumn
cesmResPartCtrlrNum = _CesmResPartCtrlrNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 2),
    _CesmResPartCtrlrNum_Type()
)
cesmResPartCtrlrNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesmResPartCtrlrNum.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartCtrlrNum.setDescription("This object identifies the controller which can be used for accessing the resources. The possible values are : par(1) : Portable Auto Route controller. : This value is applicable in Release 1.x. pnni(2): PNNI Controller. : This value is applicable in Release 2.x. tag(3) : MPLS(Formerly known as Tag Switch)Controller")


class _CesmResPartRowStatus_Type(Integer32):
    """Custom type cesmResPartRowStatus based on Integer32"""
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


_CesmResPartRowStatus_Type.__name__ = "Integer32"
_CesmResPartRowStatus_Object = MibTableColumn
cesmResPartRowStatus = _CesmResPartRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 3),
    _CesmResPartRowStatus_Type()
)
cesmResPartRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartRowStatus.setDescription("This object is used for adding/deleting/modifying resource partition on a CES port. In MGX Release 1.x: To add an entry, this object should be set to add(1), value for other objects should not be specified. In MGX Release 2.x: To add an entry, this object should be set to add(1). To delete an entry, this object has to be set to del(2). The resource partition can be deleted only after deleting all the connections (LCNs).")


class _CesmResPartNumOfLcnAvail_Type(Integer32):
    """Custom type cesmResPartNumOfLcnAvail based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CesmResPartNumOfLcnAvail_Type.__name__ = "Integer32"
_CesmResPartNumOfLcnAvail_Object = MibTableColumn
cesmResPartNumOfLcnAvail = _CesmResPartNumOfLcnAvail_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 4),
    _CesmResPartNumOfLcnAvail_Type()
)
cesmResPartNumOfLcnAvail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartNumOfLcnAvail.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartNumOfLcnAvail.setDescription("This represents number of LCNs available for this controller and this port. In CESM-T3/E3 and 8-T1/E1,this value is 1.")


class _CesmResPartLcnLow_Type(Integer32):
    """Custom type cesmResPartLcnLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CesmResPartLcnLow_Type.__name__ = "Integer32"
_CesmResPartLcnLow_Object = MibTableColumn
cesmResPartLcnLow = _CesmResPartLcnLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 5),
    _CesmResPartLcnLow_Type()
)
cesmResPartLcnLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartLcnLow.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartLcnLow.setDescription("This represents low end of reserved LCN In CESM-8T1/E1 and T3/E3, this refers to the logical port.")


class _CesmResPartLcnHigh_Type(Integer32):
    """Custom type cesmResPartLcnHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CesmResPartLcnHigh_Type.__name__ = "Integer32"
_CesmResPartLcnHigh_Object = MibTableColumn
cesmResPartLcnHigh = _CesmResPartLcnHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 6),
    _CesmResPartLcnHigh_Type()
)
cesmResPartLcnHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartLcnHigh.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartLcnHigh.setDescription("This represents high end of reserved LCN In CESM-8T1/E1 and T3/E3, this refers to the logical port.")


class _CesmResPartIngrPctBW_Type(Integer32):
    """Custom type cesmResPartIngrPctBW based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CesmResPartIngrPctBW_Type.__name__ = "Integer32"
_CesmResPartIngrPctBW_Object = MibTableColumn
cesmResPartIngrPctBW = _CesmResPartIngrPctBW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 7),
    _CesmResPartIngrPctBW_Type()
)
cesmResPartIngrPctBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartIngrPctBW.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartIngrPctBW.setDescription("The percentage of total ingress bandwidth reserved. In CESM-8T1/E1 and T3/E3, as there is only one LCN per port and it could be used by only one controller,this value is 100% for that controller. ")


class _CesmResPartEgrPctBW_Type(Integer32):
    """Custom type cesmResPartEgrPctBW based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CesmResPartEgrPctBW_Type.__name__ = "Integer32"
_CesmResPartEgrPctBW_Object = MibTableColumn
cesmResPartEgrPctBW = _CesmResPartEgrPctBW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 8),
    _CesmResPartEgrPctBW_Type()
)
cesmResPartEgrPctBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartEgrPctBW.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartEgrPctBW.setDescription("The percentage of total egress bandwidth reserved In CESM-8T1/E1 and T3/E3, as there is only one LCN per port and it could be used by only one controller,this value is 100% for that controller.")


class _CesmResPartCtrlrID_Type(Integer32):
    """Custom type cesmResPartCtrlrID based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CesmResPartCtrlrID_Type.__name__ = "Integer32"
_CesmResPartCtrlrID_Object = MibTableColumn
cesmResPartCtrlrID = _CesmResPartCtrlrID_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 2, 1, 1, 9),
    _CesmResPartCtrlrID_Type()
)
cesmResPartCtrlrID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmResPartCtrlrID.setStatus("current")
if mibBuilder.loadTexts:
    cesmResPartCtrlrID.setDescription("This is the controller identifier for the resource patition. The default value is set for PNNI controller.")
_CwcRsrcPartMIBConformance_ObjectIdentity = ObjectIdentity
cwcRsrcPartMIBConformance = _CwcRsrcPartMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 41, 2)
)
_CwcRsrcPartMIBCompliances_ObjectIdentity = ObjectIdentity
cwcRsrcPartMIBCompliances = _CwcRsrcPartMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 41, 2, 1)
)
_CwcRsrcPartMIBGroups_ObjectIdentity = ObjectIdentity
cwcRsrcPartMIBGroups = _CwcRsrcPartMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 41, 2, 2)
)

# Managed Objects groups

ciscoWanCesRsrcPartGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 41, 2, 2, 1)
)
ciscoWanCesRsrcPartGroup.setObjects(
      *(("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartPortNum"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartCtrlrNum"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartRowStatus"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartNumOfLcnAvail"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartLcnLow"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartLcnHigh"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartIngrPctBW"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartEgrPctBW"),
        ("CISCO-WAN-CES-RSRC-PART-MIB", "cesmResPartCtrlrID"))
)
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartGroup.setDescription("A collection of objects providing the resource partition configuration on CES ports.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanCesRsrcPartCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 41, 2, 1, 1)
)
ciscoWanCesRsrcPartCompliance.setObjects(
    ("CISCO-WAN-CES-RSRC-PART-MIB", "ciscoWanCesRsrcPartGroup")
)
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanCesRsrcPartCompliance.setDescription("The compliance statement for entities which implement the Broad band Interface Resource Partition MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-CES-RSRC-PART-MIB",
    **{"cesmPortCnfResPartGrp": cesmPortCnfResPartGrp,
       "cesmPortCnfResPartGrpTable": cesmPortCnfResPartGrpTable,
       "cesmPortCnfResPartGrpEntry": cesmPortCnfResPartGrpEntry,
       "cesmResPartPortNum": cesmResPartPortNum,
       "cesmResPartCtrlrNum": cesmResPartCtrlrNum,
       "cesmResPartRowStatus": cesmResPartRowStatus,
       "cesmResPartNumOfLcnAvail": cesmResPartNumOfLcnAvail,
       "cesmResPartLcnLow": cesmResPartLcnLow,
       "cesmResPartLcnHigh": cesmResPartLcnHigh,
       "cesmResPartIngrPctBW": cesmResPartIngrPctBW,
       "cesmResPartEgrPctBW": cesmResPartEgrPctBW,
       "cesmResPartCtrlrID": cesmResPartCtrlrID,
       "ciscoWanCesRsrcPartMIB": ciscoWanCesRsrcPartMIB,
       "cwcRsrcPartMIBConformance": cwcRsrcPartMIBConformance,
       "cwcRsrcPartMIBCompliances": cwcRsrcPartMIBCompliances,
       "ciscoWanCesRsrcPartCompliance": ciscoWanCesRsrcPartCompliance,
       "cwcRsrcPartMIBGroups": cwcRsrcPartMIBGroups,
       "ciscoWanCesRsrcPartGroup": ciscoWanCesRsrcPartGroup}
)
