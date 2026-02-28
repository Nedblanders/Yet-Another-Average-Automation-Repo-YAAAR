# SNMP MIB module (CISCO-WAN-FEEDER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-FEEDER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:18 2026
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

ciscoWanFeederMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 15)
)
if mibBuilder.loadTexts:
    ciscoWanFeederMIB.setRevisions(
        ("2003-03-27 00:00",
         "2000-10-10 00:00",
         "2000-04-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanFeederMIB.setLastUpdated("200303270000Z")
if mibBuilder.loadTexts:
    ciscoWanFeederMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanFeederMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanFeederMIB.setDescription("This MIB is used for configuring a port on an ATM switch module to be aware of feeder connection information. Terminology: AR - Auto Route, a CISCO proprietary feature, provides connection management for network with only CISCO nodes such as BPX or IGX. Feeder - An external ATM switch, which does not have PNNI feature, connected to an ATM switch that supports PNNI to provide LMI. LMI - Local Management Interface is an interface to provide a set of enhancements to Frame Relay specification for managing complex internetworks. LMI extensions include global addressing, virtual-circuit status messages, and multicasting. XLMI - The Extended LMI is a type of LMI which is implemented in an AR + PNNI network.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CwfMIBObjects_ObjectIdentity = ObjectIdentity
cwfMIBObjects = _CwfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1)
)
_CwfFeeder_ObjectIdentity = ObjectIdentity
cwfFeeder = _CwfFeeder_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1)
)
_CwfFeederTable_Object = MibTable
cwfFeederTable = _CwfFeederTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwfFeederTable.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederTable.setDescription("This table contains the entries for the feeders. It is used for addition or deletion of feeders and to support LMI on the feeders. The information in these entries are advertised to LMI using a system dependent implementation when an entry is created/activated. This table can also be applicable to XLMI.")
_CwfFeederEntry_Object = MibTableRow
cwfFeederEntry = _CwfFeederEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1)
)
cwfFeederEntry.setIndexNames(
    (0, "CISCO-WAN-FEEDER-MIB", "cwfFeederIfNum"),
)
if mibBuilder.loadTexts:
    cwfFeederEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederEntry.setDescription("An entry in cwfFeederTable.")
_CwfFeederIfNum_Type = InterfaceIndex
_CwfFeederIfNum_Object = MibTableColumn
cwfFeederIfNum = _CwfFeederIfNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 1),
    _CwfFeederIfNum_Type()
)
cwfFeederIfNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwfFeederIfNum.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederIfNum.setDescription("This is an unique interface number of an ATM virtual interface. The value of this object is equal to the ifIndex of the ATM virtual interface interface identified by ifType atmVirtual(149).")
_CwfFeederName_Type = DisplayString
_CwfFeederName_Object = MibTableColumn
cwfFeederName = _CwfFeederName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 2),
    _CwfFeederName_Type()
)
cwfFeederName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfFeederName.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederName.setDescription("This is the name of the feeder. It contains a string of length zero, if the feeder name is not available.")
_CwfLanIP_Type = IpAddress
_CwfLanIP_Object = MibTableColumn
cwfLanIP = _CwfLanIP_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 3),
    _CwfLanIP_Type()
)
cwfLanIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfLanIP.setStatus("current")
if mibBuilder.loadTexts:
    cwfLanIP.setDescription("This is the LAN IP address of the feeder. This IP address is used for ethernet interface.")
_CwfNetIP_Type = IpAddress
_CwfNetIP_Object = MibTableColumn
cwfNetIP = _CwfNetIP_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 4),
    _CwfNetIP_Type()
)
cwfNetIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfNetIP.setStatus("current")
if mibBuilder.loadTexts:
    cwfNetIP.setDescription("This is the network IP address of the feeder. This IP address is used for ATM interface.")


class _CwfRemoteShelf_Type(Integer32):
    """Custom type cwfRemoteShelf based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_CwfRemoteShelf_Type.__name__ = "Integer32"
_CwfRemoteShelf_Object = MibTableColumn
cwfRemoteShelf = _CwfRemoteShelf_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 5),
    _CwfRemoteShelf_Type()
)
cwfRemoteShelf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfRemoteShelf.setStatus("current")
if mibBuilder.loadTexts:
    cwfRemoteShelf.setDescription("This is the remote shelf number of the feeder module.")


class _CwfRemoteSlot_Type(Integer32):
    """Custom type cwfRemoteSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CwfRemoteSlot_Type.__name__ = "Integer32"
_CwfRemoteSlot_Object = MibTableColumn
cwfRemoteSlot = _CwfRemoteSlot_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 6),
    _CwfRemoteSlot_Type()
)
cwfRemoteSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfRemoteSlot.setStatus("current")
if mibBuilder.loadTexts:
    cwfRemoteSlot.setDescription("This is the remote slot number of the feeder module.")


class _CwfRemotePort_Type(Integer32):
    """Custom type cwfRemotePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CwfRemotePort_Type.__name__ = "Integer32"
_CwfRemotePort_Object = MibTableColumn
cwfRemotePort = _CwfRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 7),
    _CwfRemotePort_Type()
)
cwfRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cwfRemotePort.setDescription("This is the remote physical port(line) number of the feeder module.")


class _CwfFeederType_Type(Integer32):
    """Custom type cwfFeederType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("fdrIPX", 1),
          ("fdrBPX", 2),
          ("fdrIpxAF", 3),
          ("fdrBASIS", 4),
          ("fdrUNKNOWN", 5),
          ("fdrUNI", 6),
          ("fdrAPS", 7),
          ("fdrIGX", 8),
          ("fdrIgxAF", 9),
          ("fdrVSI", 10),
          ("fdrPAR", 11),
          ("fdrNON", 12))
    )


_CwfFeederType_Type.__name__ = "Integer32"
_CwfFeederType_Object = MibTableColumn
cwfFeederType = _CwfFeederType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 8),
    _CwfFeederType_Type()
)
cwfFeederType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfFeederType.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederType.setDescription("This identifies the feeeder type. fdrNON(12) is applicable when cwfLMIType is xLMI(2). Other values are applicable for cwfLMIType = feeder(1). The possible values are: fdrIPX -- Feeder is an IPX node in a routing network fdrBPX -- Feeder is an BPX node in a routing network fdrIpxAF -- Feeder is a stand-alone IPX node fdrBASIS -- Feeder is a stand-alone BASIS node fdrUNKNOWN -- Feeder is unknown fdrUNI -- Feeder is a UNI AIT (phase 0) fdrAPS -- Feeder is an APS (Adjunct Processor Shelf) fdrIGX -- Feeder is an IGX node in a routing network fdrIgxAF -- Feeder is a stand-alone IGX node fdrVSI -- Feeder is an VSI Controller fdrPAR -- Feeder is a PAR fdrNON -- Non-feeder type")


class _CwfModelNumber_Type(Integer32):
    """Custom type cwfModelNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwfModelNumber_Type.__name__ = "Integer32"
_CwfModelNumber_Object = MibTableColumn
cwfModelNumber = _CwfModelNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 9),
    _CwfModelNumber_Type()
)
cwfModelNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfModelNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwfModelNumber.setDescription("This identifies the feeder model number.")


class _CwfLMIAdminStatus_Type(Integer32):
    """Custom type cwfLMIAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CwfLMIAdminStatus_Type.__name__ = "Integer32"
_CwfLMIAdminStatus_Object = MibTableColumn
cwfLMIAdminStatus = _CwfLMIAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 10),
    _CwfLMIAdminStatus_Type()
)
cwfLMIAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwfLMIAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwfLMIAdminStatus.setDescription("This provides the feeder LMI admin state configuration capabilities for the desired state of interface. The value of this object is ignored during row creation.")


class _CwfLMIOperStatus_Type(Integer32):
    """Custom type cwfLMIOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CwfLMIOperStatus_Type.__name__ = "Integer32"
_CwfLMIOperStatus_Object = MibTableColumn
cwfLMIOperStatus = _CwfLMIOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 11),
    _CwfLMIOperStatus_Type()
)
cwfLMIOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfLMIOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwfLMIOperStatus.setDescription("This provides the operational state of the LMI connection.")


class _CwfFeederNodeAlarm_Type(Integer32):
    """Custom type cwfFeederNodeAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("clear", 1),
          ("minor", 2),
          ("major", 3),
          ("critical", 4),
          ("unknown", 5))
    )


_CwfFeederNodeAlarm_Type.__name__ = "Integer32"
_CwfFeederNodeAlarm_Object = MibTableColumn
cwfFeederNodeAlarm = _CwfFeederNodeAlarm_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 12),
    _CwfFeederNodeAlarm_Type()
)
cwfFeederNodeAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwfFeederNodeAlarm.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederNodeAlarm.setDescription("This identifies the feeder node alarm status. It provides the alarm status in hierarchical order where by if there are no feeder node alarms, it is signified by <clear>. If minor alarms, with no major alarms, it is signified by <minor>. If the node has one or more major alarms, irrespective of the minor alarm status, then it is signified by <major>.")
_CwfFeederRowStatus_Type = RowStatus
_CwfFeederRowStatus_Object = MibTableColumn
cwfFeederRowStatus = _CwfFeederRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 13),
    _CwfFeederRowStatus_Type()
)
cwfFeederRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwfFeederRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederRowStatus.setDescription("This is used for adding or deleting a feeder entry. The row can be created by setting this object to 'createAndGo(4)'. The row can be deleted by setting this object to 'destroy(6)'. No other values are supported.")


class _CwfLMIType_Type(Integer32):
    """Custom type cwfLMIType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("feeder", 1),
          ("xLMI", 2))
    )


_CwfLMIType_Type.__name__ = "Integer32"
_CwfLMIType_Object = MibTableColumn
cwfLMIType = _CwfLMIType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 1, 1, 1, 1, 14),
    _CwfLMIType_Type()
)
cwfLMIType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwfLMIType.setStatus("current")
if mibBuilder.loadTexts:
    cwfLMIType.setDescription("This identifies the LMI type. It identifies the type of network to which the LMI port is connected to.")
_CwfMIBConformance_ObjectIdentity = ObjectIdentity
cwfMIBConformance = _CwfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3)
)
_CwfMIBCompliances_ObjectIdentity = ObjectIdentity
cwfMIBCompliances = _CwfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3, 1)
)
_CwfMIBGroups_ObjectIdentity = ObjectIdentity
cwfMIBGroups = _CwfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3, 2)
)

# Managed Objects groups

cwfFeederGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3, 2, 1)
)
cwfFeederGroup.setObjects(
      *(("CISCO-WAN-FEEDER-MIB", "cwfFeederName"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLanIP"),
        ("CISCO-WAN-FEEDER-MIB", "cwfNetIP"),
        ("CISCO-WAN-FEEDER-MIB", "cwfRemoteShelf"),
        ("CISCO-WAN-FEEDER-MIB", "cwfRemoteSlot"),
        ("CISCO-WAN-FEEDER-MIB", "cwfRemotePort"),
        ("CISCO-WAN-FEEDER-MIB", "cwfFeederType"),
        ("CISCO-WAN-FEEDER-MIB", "cwfModelNumber"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLMIAdminStatus"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLMIOperStatus"),
        ("CISCO-WAN-FEEDER-MIB", "cwfFeederNodeAlarm"),
        ("CISCO-WAN-FEEDER-MIB", "cwfFeederRowStatus"))
)
if mibBuilder.loadTexts:
    cwfFeederGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cwfFeederGroup.setDescription("The objects related to configuring a feeder.")

cwfFeederGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3, 2, 2)
)
cwfFeederGroup2.setObjects(
      *(("CISCO-WAN-FEEDER-MIB", "cwfFeederName"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLanIP"),
        ("CISCO-WAN-FEEDER-MIB", "cwfNetIP"),
        ("CISCO-WAN-FEEDER-MIB", "cwfRemoteShelf"),
        ("CISCO-WAN-FEEDER-MIB", "cwfRemoteSlot"),
        ("CISCO-WAN-FEEDER-MIB", "cwfRemotePort"),
        ("CISCO-WAN-FEEDER-MIB", "cwfFeederType"),
        ("CISCO-WAN-FEEDER-MIB", "cwfModelNumber"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLMIAdminStatus"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLMIOperStatus"),
        ("CISCO-WAN-FEEDER-MIB", "cwfFeederNodeAlarm"),
        ("CISCO-WAN-FEEDER-MIB", "cwfFeederRowStatus"),
        ("CISCO-WAN-FEEDER-MIB", "cwfLMIType"))
)
if mibBuilder.loadTexts:
    cwfFeederGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cwfFeederGroup2.setDescription("The objects related to configuring feeder and non-feeder(XLMI).")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3, 1, 1)
)
cwfMIBCompliance.setObjects(
    ("CISCO-WAN-FEEDER-MIB", "cwfFeederGroup")
)
if mibBuilder.loadTexts:
    cwfMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cwfMIBCompliance.setDescription("The compliance statement for feeder group.")

cwfMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 15, 3, 1, 2)
)
cwfMIBCompliance2.setObjects(
    ("CISCO-WAN-FEEDER-MIB", "cwfFeederGroup2")
)
if mibBuilder.loadTexts:
    cwfMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwfMIBCompliance2.setDescription("The Compliance statement for feeder group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-FEEDER-MIB",
    **{"ciscoWanFeederMIB": ciscoWanFeederMIB,
       "cwfMIBObjects": cwfMIBObjects,
       "cwfFeeder": cwfFeeder,
       "cwfFeederTable": cwfFeederTable,
       "cwfFeederEntry": cwfFeederEntry,
       "cwfFeederIfNum": cwfFeederIfNum,
       "cwfFeederName": cwfFeederName,
       "cwfLanIP": cwfLanIP,
       "cwfNetIP": cwfNetIP,
       "cwfRemoteShelf": cwfRemoteShelf,
       "cwfRemoteSlot": cwfRemoteSlot,
       "cwfRemotePort": cwfRemotePort,
       "cwfFeederType": cwfFeederType,
       "cwfModelNumber": cwfModelNumber,
       "cwfLMIAdminStatus": cwfLMIAdminStatus,
       "cwfLMIOperStatus": cwfLMIOperStatus,
       "cwfFeederNodeAlarm": cwfFeederNodeAlarm,
       "cwfFeederRowStatus": cwfFeederRowStatus,
       "cwfLMIType": cwfLMIType,
       "cwfMIBConformance": cwfMIBConformance,
       "cwfMIBCompliances": cwfMIBCompliances,
       "cwfMIBCompliance": cwfMIBCompliance,
       "cwfMIBCompliance2": cwfMIBCompliance2,
       "cwfMIBGroups": cwfMIBGroups,
       "cwfFeederGroup": cwfFeederGroup,
       "cwfFeederGroup2": cwfFeederGroup2}
)
