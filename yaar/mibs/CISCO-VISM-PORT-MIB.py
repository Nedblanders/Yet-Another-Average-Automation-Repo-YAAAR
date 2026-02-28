# SNMP MIB module (CISCO-VISM-PORT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-PORT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:54 2026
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

ciscoVismPortMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 92)
)
if mibBuilder.loadTexts:
    ciscoVismPortMIB.setRevisions(
        ("2003-10-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVismPortMIB.setLastUpdated("200310160000Z")
if mibBuilder.loadTexts:
    ciscoVismPortMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismPortMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismPortMIB.setDescription("The MIB module containing Port information for VISM service module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismPortCnfGrp_ObjectIdentity = ObjectIdentity
vismPortCnfGrp = _VismPortCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1)
)
_VismPortCnfGrpTable_Object = MibTable
vismPortCnfGrpTable = _VismPortCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1)
)
if mibBuilder.loadTexts:
    vismPortCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismPortCnfGrpTable.setDescription("Port configuration table for the virtual port. Only one entry is allowed in this table. ")
_VismPortCnfGrpEntry_Object = MibTableRow
vismPortCnfGrpEntry = _VismPortCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1)
)
vismPortCnfGrpEntry.setIndexNames(
    (0, "CISCO-VISM-PORT-MIB", "vismPortNum"),
)
if mibBuilder.loadTexts:
    vismPortCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismPortCnfGrpEntry.setDescription(" An entry for logical port. ")


class _VismPortNum_Type(Integer32):
    """Custom type vismPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismPortNum_Type.__name__ = "Integer32"
_VismPortNum_Object = MibTableColumn
vismPortNum = _VismPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 1),
    _VismPortNum_Type()
)
vismPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismPortNum.setStatus("current")
if mibBuilder.loadTexts:
    vismPortNum.setDescription("This is a logical port number. If PXM1 (Processor Switch Module) is the PXM used on the shelf this object should be set to 1. For PXM1E this object should be set to 255. ")


class _VismPortRowStatus_Type(Integer32):
    """Custom type vismPortRowStatus based on Integer32"""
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


_VismPortRowStatus_Type.__name__ = "Integer32"
_VismPortRowStatus_Object = MibTableColumn
vismPortRowStatus = _VismPortRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 2),
    _VismPortRowStatus_Type()
)
vismPortRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismPortRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismPortRowStatus.setDescription("The object add, delete or modify a port. 'add' - add a port, a port acn only be added if the status is in 'del'. 'del' - delete a port, once a port is deleted the status is chane to 'del'. The port can only be deleted after deleting all the connections and the resource partition. 'mod' - modify a port and change status to 'mod'. ")


class _VismPortLineNum_Type(Integer32):
    """Custom type vismPortLineNum based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_VismPortLineNum_Type.__name__ = "Integer32"
_VismPortLineNum_Object = MibTableColumn
vismPortLineNum = _VismPortLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 3),
    _VismPortLineNum_Type()
)
vismPortLineNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismPortLineNum.setStatus("current")
if mibBuilder.loadTexts:
    vismPortLineNum.setDescription("This represents the line number to which this port is associated. Since the network port is not associated with any line, line number 0 is returned on a GET. ")


class _VismPortType_Type(Integer32):
    """Custom type vismPortType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("voIP", 1),
          ("userPort", 2))
    )


_VismPortType_Type.__name__ = "Integer32"
_VismPortType_Object = MibTableColumn
vismPortType = _VismPortType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 4),
    _VismPortType_Type()
)
vismPortType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismPortType.setStatus("current")
if mibBuilder.loadTexts:
    vismPortType.setDescription("The value of this object is always set to 'voIP'. It indicates that network port. The same value is used even when VISM supports VoAAL1 or VoAAL2. ")


class _VismPortDs0ConfigBitMap_Type(Integer32):
    """Custom type vismPortDs0ConfigBitMap based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_VismPortDs0ConfigBitMap_Type.__name__ = "Integer32"
_VismPortDs0ConfigBitMap_Object = MibTableColumn
vismPortDs0ConfigBitMap = _VismPortDs0ConfigBitMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 5),
    _VismPortDs0ConfigBitMap_Type()
)
vismPortDs0ConfigBitMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismPortDs0ConfigBitMap.setStatus("current")
if mibBuilder.loadTexts:
    vismPortDs0ConfigBitMap.setDescription("This respesents the bit map of DS0s which is used to create this port. Bit 0 represents DS0-1. Since this object is not applicable to the network port, value 0 is returned on a GET. ")


class _VismPortSpeed_Type(Integer32):
    """Custom type vismPortSpeed based on Integer32"""
    defaultValue = 5651320

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5651320),
    )


_VismPortSpeed_Type.__name__ = "Integer32"
_VismPortSpeed_Object = MibTableColumn
vismPortSpeed = _VismPortSpeed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 6),
    _VismPortSpeed_Type()
)
vismPortSpeed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismPortSpeed.setStatus("current")
if mibBuilder.loadTexts:
    vismPortSpeed.setDescription("The speed of the port in cells per second. It is used by VISM card to advertise virtual port bandwidth to the controller, SVC(Switched Virtual Circuit) and PVC(Permanent Virtual Circuit) connection admission control and aggregate traffic clipping. This object can be modified only when there is no existing resource partition on the port. ")


class _VismPortState_Type(Integer32):
    """Custom type vismPortState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("active", 2))
    )


_VismPortState_Type.__name__ = "Integer32"
_VismPortState_Object = MibTableColumn
vismPortState = _VismPortState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 2, 1, 1, 1, 7),
    _VismPortState_Type()
)
vismPortState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismPortState.setStatus("current")
if mibBuilder.loadTexts:
    vismPortState.setDescription("This object indicates the state of the port. ")
_CiscoVismPortMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismPortMIBConformance = _CiscoVismPortMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 92, 2)
)
_CiscoVismPortMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismPortMIBGroups = _CiscoVismPortMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 92, 2, 1)
)
_CiscoVismPortMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismPortMIBCompliances = _CiscoVismPortMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 92, 2, 2)
)

# Managed Objects groups

ciscoVismPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 92, 2, 1, 1)
)
ciscoVismPortGroup.setObjects(
      *(("CISCO-VISM-PORT-MIB", "vismPortNum"),
        ("CISCO-VISM-PORT-MIB", "vismPortRowStatus"),
        ("CISCO-VISM-PORT-MIB", "vismPortLineNum"),
        ("CISCO-VISM-PORT-MIB", "vismPortType"),
        ("CISCO-VISM-PORT-MIB", "vismPortDs0ConfigBitMap"),
        ("CISCO-VISM-PORT-MIB", "vismPortSpeed"),
        ("CISCO-VISM-PORT-MIB", "vismPortState"))
)
if mibBuilder.loadTexts:
    ciscoVismPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismPortGroup.setDescription("The collection of objects which are used to represent VISM Port information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismPortCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 92, 2, 2, 1)
)
ciscoVismPortCompliance.setObjects(
    ("CISCO-VISM-PORT-MIB", "ciscoVismPortGroup")
)
if mibBuilder.loadTexts:
    ciscoVismPortCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismPortCompliance.setDescription("The compliance statement for objects related to VISM Port module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-PORT-MIB",
    **{"vismPortCnfGrp": vismPortCnfGrp,
       "vismPortCnfGrpTable": vismPortCnfGrpTable,
       "vismPortCnfGrpEntry": vismPortCnfGrpEntry,
       "vismPortNum": vismPortNum,
       "vismPortRowStatus": vismPortRowStatus,
       "vismPortLineNum": vismPortLineNum,
       "vismPortType": vismPortType,
       "vismPortDs0ConfigBitMap": vismPortDs0ConfigBitMap,
       "vismPortSpeed": vismPortSpeed,
       "vismPortState": vismPortState,
       "ciscoVismPortMIB": ciscoVismPortMIB,
       "ciscoVismPortMIBConformance": ciscoVismPortMIBConformance,
       "ciscoVismPortMIBGroups": ciscoVismPortMIBGroups,
       "ciscoVismPortGroup": ciscoVismPortGroup,
       "ciscoVismPortMIBCompliances": ciscoVismPortMIBCompliances,
       "ciscoVismPortCompliance": ciscoVismPortCompliance}
)
