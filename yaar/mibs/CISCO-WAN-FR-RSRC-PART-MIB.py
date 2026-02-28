# SNMP MIB module (CISCO-WAN-FR-RSRC-PART-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-FR-RSRC-PART-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:31 2026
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

(frPortCnfResPartGrp,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "frPortCnfResPartGrp")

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

ciscoWanFrRsrcPartMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 45)
)
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartMIB.setRevisions(
        ("2002-09-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartMIB.setLastUpdated("200209040000Z")
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartMIB.setDescription("The MIB module to configure the resource partition on Frame Relay Ports. Terminlogies used: LCN : Logical Connection Number. DLCI : Data Link Connection Identifier. A unique number assigned to a PVC endpoint in a frame relay network. This identifies a particular PVC endpoint within a user's access channel in a frame relay network and has local significance only to that channel.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_FrPortCnfResPartGrpTable_Object = MibTable
frPortCnfResPartGrpTable = _FrPortCnfResPartGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    frPortCnfResPartGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfResPartGrpTable.setDescription("This table is for configuring resource partition parameters. A resource partition is configured on frame relay port. The frame relay port if available in ifTable is identified by ifType values frameRelayService(44) and frForward(158).")
_FrPortCnfResPartGrpEntry_Object = MibTableRow
frPortCnfResPartGrpEntry = _FrPortCnfResPartGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1)
)
frPortCnfResPartGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-RSRC-PART-MIB", "frResPartPortNum"),
    (0, "CISCO-WAN-FR-RSRC-PART-MIB", "frResPartCtrlrNum"),
)
if mibBuilder.loadTexts:
    frPortCnfResPartGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfResPartGrpEntry.setDescription("An entry for a resource partition. A resource partition has to be created before connections can be added on a frame relay port.")


class _FrResPartPortNum_Type(Integer32):
    """Custom type frResPartPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_FrResPartPortNum_Type.__name__ = "Integer32"
_FrResPartPortNum_Object = MibTableColumn
frResPartPortNum = _FrResPartPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 1),
    _FrResPartPortNum_Type()
)
frResPartPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    frResPartPortNum.setStatus("current")
if mibBuilder.loadTexts:
    frResPartPortNum.setReference("portNum object in CISCO-WAN-FR-PORT-MIB.my")
if mibBuilder.loadTexts:
    frResPartPortNum.setDescription("The value of this object identifies the frame relay port. The value of this object must be same as the value of 'portNum' from frPortCnfPortGrpTable. If frame relay port is available in ifTable, then the value of this object must be same as the ifIndex value of frame relay ports with ifType frameRelayService(44) and frForward(158).")


class _FrResPartCtrlrNum_Type(Integer32):
    """Custom type frResPartCtrlrNum based on Integer32"""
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


_FrResPartCtrlrNum_Type.__name__ = "Integer32"
_FrResPartCtrlrNum_Object = MibTableColumn
frResPartCtrlrNum = _FrResPartCtrlrNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 2),
    _FrResPartCtrlrNum_Type()
)
frResPartCtrlrNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    frResPartCtrlrNum.setStatus("current")
if mibBuilder.loadTexts:
    frResPartCtrlrNum.setDescription("This object identifies the controller which can be used for accessing the resources. The possible values are : par(1) : Portable Auto Route controller. : This value is applicable in Release 1.x. pnni(2): PNNI Controller. : This value is applicable in Release 2.x. tag(3) : MPLS(Formerly known as Tag Switch)Controller ")


class _FrResPartRowStatus_Type(Integer32):
    """Custom type frResPartRowStatus based on Integer32"""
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


_FrResPartRowStatus_Type.__name__ = "Integer32"
_FrResPartRowStatus_Object = MibTableColumn
frResPartRowStatus = _FrResPartRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 3),
    _FrResPartRowStatus_Type()
)
frResPartRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    frResPartRowStatus.setDescription("This object is used for adding/deleting/modifying resource partition on a frame relay port. In MGX Release 1.x: To add an entry, this object should be set to add, value for other objects should not be specified. FRSM will choose default values for all other objects. In MGX Release 2.x: To add an entry, this object should be set to add, value for frResPartCtrlrID may be specified. FRSM will choose default values for all other objects. To delete an entry, this object has to be set to del. Currently the value mod is not supported. The resource partition can be deleted only after deleting all the connections (LCNs).")


class _FrResPartNumOfLcnAvail_Type(Integer32):
    """Custom type frResPartNumOfLcnAvail based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16000),
    )


_FrResPartNumOfLcnAvail_Type.__name__ = "Integer32"
_FrResPartNumOfLcnAvail_Object = MibTableColumn
frResPartNumOfLcnAvail = _FrResPartNumOfLcnAvail_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 4),
    _FrResPartNumOfLcnAvail_Type()
)
frResPartNumOfLcnAvail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartNumOfLcnAvail.setStatus("current")
if mibBuilder.loadTexts:
    frResPartNumOfLcnAvail.setDescription(" This represents number of LCNs available for this controller and this port. FRSM VHS 2CT3 can support LCNs upto 4000. FRSM12 can support LCNs upto 16000. ")


class _FrResPartDlciLow_Type(Integer32):
    """Custom type frResPartDlciLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8388607),
    )


_FrResPartDlciLow_Type.__name__ = "Integer32"
_FrResPartDlciLow_Object = MibTableColumn
frResPartDlciLow = _FrResPartDlciLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 5),
    _FrResPartDlciLow_Type()
)
frResPartDlciLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartDlciLow.setStatus("current")
if mibBuilder.loadTexts:
    frResPartDlciLow.setDescription("This represents low end of reserved DLCI.")


class _FrResPartDlciHigh_Type(Integer32):
    """Custom type frResPartDlciHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8388607),
    )


_FrResPartDlciHigh_Type.__name__ = "Integer32"
_FrResPartDlciHigh_Object = MibTableColumn
frResPartDlciHigh = _FrResPartDlciHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 6),
    _FrResPartDlciHigh_Type()
)
frResPartDlciHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartDlciHigh.setStatus("current")
if mibBuilder.loadTexts:
    frResPartDlciHigh.setDescription("This represents high end of reserved DLCI.")


class _FrResPartIngrPctBW_Type(Integer32):
    """Custom type frResPartIngrPctBW based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_FrResPartIngrPctBW_Type.__name__ = "Integer32"
_FrResPartIngrPctBW_Object = MibTableColumn
frResPartIngrPctBW = _FrResPartIngrPctBW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 7),
    _FrResPartIngrPctBW_Type()
)
frResPartIngrPctBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartIngrPctBW.setStatus("current")
if mibBuilder.loadTexts:
    frResPartIngrPctBW.setUnits("percentage")
if mibBuilder.loadTexts:
    frResPartIngrPctBW.setDescription("The percentage of total ingress bandwidth reserved.")


class _FrResPartEgrPctBW_Type(Integer32):
    """Custom type frResPartEgrPctBW based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_FrResPartEgrPctBW_Type.__name__ = "Integer32"
_FrResPartEgrPctBW_Object = MibTableColumn
frResPartEgrPctBW = _FrResPartEgrPctBW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 8),
    _FrResPartEgrPctBW_Type()
)
frResPartEgrPctBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartEgrPctBW.setStatus("current")
if mibBuilder.loadTexts:
    frResPartEgrPctBW.setUnits("percentage")
if mibBuilder.loadTexts:
    frResPartEgrPctBW.setDescription("The percentage of total egress bandwidth reserved.")


class _FrResPartCtrlrID_Type(Integer32):
    """Custom type frResPartCtrlrID based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_FrResPartCtrlrID_Type.__name__ = "Integer32"
_FrResPartCtrlrID_Object = MibTableColumn
frResPartCtrlrID = _FrResPartCtrlrID_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 5, 1, 1, 9),
    _FrResPartCtrlrID_Type()
)
frResPartCtrlrID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    frResPartCtrlrID.setStatus("current")
if mibBuilder.loadTexts:
    frResPartCtrlrID.setDescription("This is the controller identifier for the resource patition. The default value is set for PNNI controller. Refer object frResPartCtrlrNum.")
_CwfRsrcPartMIBConformance_ObjectIdentity = ObjectIdentity
cwfRsrcPartMIBConformance = _CwfRsrcPartMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 45, 2)
)
_CwfRsrcPartMIBCompliances_ObjectIdentity = ObjectIdentity
cwfRsrcPartMIBCompliances = _CwfRsrcPartMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 45, 2, 1)
)
_CwfRsrcPartMIBGroups_ObjectIdentity = ObjectIdentity
cwfRsrcPartMIBGroups = _CwfRsrcPartMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 45, 2, 2)
)

# Managed Objects groups

ciscoWanFrRsrcPartGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 45, 2, 2, 1)
)
ciscoWanFrRsrcPartGroup.setObjects(
      *(("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartPortNum"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartCtrlrNum"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartRowStatus"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartNumOfLcnAvail"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartDlciLow"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartDlciHigh"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartIngrPctBW"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartEgrPctBW"),
        ("CISCO-WAN-FR-RSRC-PART-MIB", "frResPartCtrlrID"))
)
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartGroup.setDescription("A collection of objects providing the Frame Relay Port resource partition configuration information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanFrRsrcPartCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 45, 2, 1, 1)
)
ciscoWanFrRsrcPartCompliance.setObjects(
    ("CISCO-WAN-FR-RSRC-PART-MIB", "ciscoWanFrRsrcPartGroup")
)
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanFrRsrcPartCompliance.setDescription("The compliance statement for entities which implement the Frame Relay Resource Partition MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-FR-RSRC-PART-MIB",
    **{"frPortCnfResPartGrpTable": frPortCnfResPartGrpTable,
       "frPortCnfResPartGrpEntry": frPortCnfResPartGrpEntry,
       "frResPartPortNum": frResPartPortNum,
       "frResPartCtrlrNum": frResPartCtrlrNum,
       "frResPartRowStatus": frResPartRowStatus,
       "frResPartNumOfLcnAvail": frResPartNumOfLcnAvail,
       "frResPartDlciLow": frResPartDlciLow,
       "frResPartDlciHigh": frResPartDlciHigh,
       "frResPartIngrPctBW": frResPartIngrPctBW,
       "frResPartEgrPctBW": frResPartEgrPctBW,
       "frResPartCtrlrID": frResPartCtrlrID,
       "ciscoWanFrRsrcPartMIB": ciscoWanFrRsrcPartMIB,
       "cwfRsrcPartMIBConformance": cwfRsrcPartMIBConformance,
       "cwfRsrcPartMIBCompliances": cwfRsrcPartMIBCompliances,
       "ciscoWanFrRsrcPartCompliance": ciscoWanFrRsrcPartCompliance,
       "cwfRsrcPartMIBGroups": cwfRsrcPartMIBGroups,
       "ciscoWanFrRsrcPartGroup": ciscoWanFrRsrcPartGroup}
)
