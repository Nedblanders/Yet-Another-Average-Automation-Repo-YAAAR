# SNMP MIB module (CISCO-UDLDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-UDLDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:43 2026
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

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoUdldpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118)
)
if mibBuilder.loadTexts:
    ciscoUdldpMIB.setRevisions(
        ("2009-11-09 09:00",
         "2007-11-27 00:00",
         "2003-02-21 00:00",
         "2002-10-10 00:00",
         "2000-04-10 00:00",
         "1998-11-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoUdldpMIB.setLastUpdated("200911090900Z")
if mibBuilder.loadTexts:
    ciscoUdldpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUdldpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoUdldpMIB.setDescription("Cisco Uni Direction Link Detection Protocol MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoUdldpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoUdldpMIBNotifs = _CiscoUdldpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 0)
)
_CiscoUdldpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoUdldpMIBObjects = _CiscoUdldpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1)
)
_CudldpGlobal_ObjectIdentity = ObjectIdentity
cudldpGlobal = _CudldpGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1)
)
_CudldpGlobalEnable_Type = TruthValue
_CudldpGlobalEnable_Object = MibScalar
cudldpGlobalEnable = _CudldpGlobalEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1, 1),
    _CudldpGlobalEnable_Type()
)
cudldpGlobalEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpGlobalEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cudldpGlobalEnable.setDescription("This variable is used to enable(true)/disable(false) Uni Direction Link Detection Protocol on the device. cudldpGlobalEnable is deprecated and replaced with cudldpGlobalMode.")


class _CudldpHelloInterval_Type(Integer32):
    """Custom type cudldpHelloInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(7, 90),
    )


_CudldpHelloInterval_Type.__name__ = "Integer32"
_CudldpHelloInterval_Object = MibScalar
cudldpHelloInterval = _CudldpHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1, 2),
    _CudldpHelloInterval_Type()
)
cudldpHelloInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    cudldpHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cudldpHelloInterval.setDescription("Indicates interval in seconds at which each port sends a hello packet to all of its neighbors at steady state when the link has been identified as bidirectional. For platforms which support cudldpHelloIntervalExt, when cudldpHelloIntervalExt reports a value less than the minimum value reportable by cudldpHelloInterval, then cudldpHelloInterval should report its minimum value of 7.")


class _CudldpGlobalMode_Type(Integer32):
    """Custom type cudldpGlobalMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("aggressive", 3))
    )


_CudldpGlobalMode_Type.__name__ = "Integer32"
_CudldpGlobalMode_Object = MibScalar
cudldpGlobalMode = _CudldpGlobalMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1, 3),
    _CudldpGlobalMode_Type()
)
cudldpGlobalMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpGlobalMode.setStatus("current")
if mibBuilder.loadTexts:
    cudldpGlobalMode.setDescription("Indicates the mode of UDLDP feature on the device. enable -- Uni Direction Link Detection Protocol is enabled on the device. disable -- Uni Directional Link Detection Protocol is disabled on the device. aggresive -- Uni Directional Link Detection protocol is enabled in aggressive mode on the device.")


class _CudldpHelloIntervalExt_Type(Unsigned32):
    """Custom type cudldpHelloIntervalExt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 90),
    )


_CudldpHelloIntervalExt_Type.__name__ = "Unsigned32"
_CudldpHelloIntervalExt_Object = MibScalar
cudldpHelloIntervalExt = _CudldpHelloIntervalExt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1, 4),
    _CudldpHelloIntervalExt_Type()
)
cudldpHelloIntervalExt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpHelloIntervalExt.setStatus("current")
if mibBuilder.loadTexts:
    cudldpHelloIntervalExt.setUnits("seconds")
if mibBuilder.loadTexts:
    cudldpHelloIntervalExt.setDescription("Indicates interval in seconds at which each port sends a hello packet to all of its neighbors at steady state when the link has been identified as bidirectional.")
_CudldpFastHelloLinkFailRptNotifEnable_Type = TruthValue
_CudldpFastHelloLinkFailRptNotifEnable_Object = MibScalar
cudldpFastHelloLinkFailRptNotifEnable = _CudldpFastHelloLinkFailRptNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1, 5),
    _CudldpFastHelloLinkFailRptNotifEnable_Type()
)
cudldpFastHelloLinkFailRptNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpFastHelloLinkFailRptNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cudldpFastHelloLinkFailRptNotifEnable.setDescription("This object specifies whether cudldpFastHelloLinkFailRptNotification is generated by the system. Setting this object value to 'true' will enable generation of cudldpFastHelloLinkFailRptNotification. Seting this object value to 'false' will disable generation of cudldpFastHelloLinkFailRptNotification.")
_CudldpFastHelloStatusChangeNotifEnable_Type = TruthValue
_CudldpFastHelloStatusChangeNotifEnable_Object = MibScalar
cudldpFastHelloStatusChangeNotifEnable = _CudldpFastHelloStatusChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 1, 6),
    _CudldpFastHelloStatusChangeNotifEnable_Type()
)
cudldpFastHelloStatusChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpFastHelloStatusChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cudldpFastHelloStatusChangeNotifEnable.setDescription("This object specifies whether cudldpFastHelloStatusChangeNotification is generated by the system. Setting this object value to 'true' will enable generation of cudldpFastHelloStatusChangeNotification. Seting this object value to 'false' will disable generation of cudldpFastHelloStatusChangeNotification.")
_CudldpInterface_ObjectIdentity = ObjectIdentity
cudldpInterface = _CudldpInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2)
)
_CudldpInterfaceTable_Object = MibTable
cudldpInterfaceTable = _CudldpInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cudldpInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cudldpInterfaceTable.setDescription("The (conceptual) table containing the status of UDLDP on the device's interfaces.")
_CudldpInterfaceEntry_Object = MibTableRow
cudldpInterfaceEntry = _CudldpInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1)
)
cudldpInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cudldpInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cudldpInterfaceEntry.setDescription("A conceptual row of cudldpInterfaceTable. An entry exists for each interface that supports UDLDP.")
_CudldpInterfaceEnable_Type = TruthValue
_CudldpInterfaceEnable_Object = MibTableColumn
cudldpInterfaceEnable = _CudldpInterfaceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 1),
    _CudldpInterfaceEnable_Type()
)
cudldpInterfaceEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpInterfaceEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cudldpInterfaceEnable.setDescription("This variable is used to enable UDLDP on this interface. If cudldpGlobalEnable is set to 'false' then this variable has no effect. cudldpInterfaceEnable is deprecated and replaced with cudldpInterfaceAdminMode.")


class _CudldpInterfaceOperStatus_Type(Integer32):
    """Custom type cudldpInterfaceOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("shutdown", 1),
          ("indeterminant", 2),
          ("biDirectional", 3),
          ("notApplicable", 4))
    )


_CudldpInterfaceOperStatus_Type.__name__ = "Integer32"
_CudldpInterfaceOperStatus_Object = MibTableColumn
cudldpInterfaceOperStatus = _CudldpInterfaceOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 2),
    _CudldpInterfaceOperStatus_Type()
)
cudldpInterfaceOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpInterfaceOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cudldpInterfaceOperStatus.setDescription("This mib object contains the following values, which has the meaning as: 'shutdown' - An Uni-Direction link has been detected and the port has been disabled. 'indeterminant' - Uni-Direction Link Detection protocol has not collected enough information to determine if the link is bi directional or not. 'biDirectional' - A bi directional link has been detected. 'notApplicable' - Uni-Direction Link Detection Protocol is disabled.")
_CudldpInterfaceAggressiveMode_Type = TruthValue
_CudldpInterfaceAggressiveMode_Object = MibTableColumn
cudldpInterfaceAggressiveMode = _CudldpInterfaceAggressiveMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 3),
    _CudldpInterfaceAggressiveMode_Type()
)
cudldpInterfaceAggressiveMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpInterfaceAggressiveMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    cudldpInterfaceAggressiveMode.setDescription("An indication of whether the UDLDP aggressive mode is enabled on this interface. If the aggressive mode is set to 'true', an active port may be shutdown in case of the abrupt loss of its neighbor(s) because the loss of communication (heartbeat) with the neighbor(s) is assumed to be caused by a fault; thus, the cudldpInterfaceOperStatus of the active port will be 'shutdown'. Instead, when the aggressive mode is set to 'false', and if there is a loss of communication with the neighbor(s), then the cudldpInterfaceOperStatus of the active port will be 'indeterminant'. Therefore, this mode is recommended only for links that don't use hubs, media converters or similar devices, and where the unexpected loss of the port's neighbor is not an admissible condition. cudldpInterfaceAggressiveMode is deprecated and replaced with cudldpInterfaceAdminMode.")


class _CudldpInterfaceAdminMode_Type(Integer32):
    """Custom type cudldpInterfaceAdminMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("aggressive", 3),
          ("default", 4))
    )


_CudldpInterfaceAdminMode_Type.__name__ = "Integer32"
_CudldpInterfaceAdminMode_Object = MibTableColumn
cudldpInterfaceAdminMode = _CudldpInterfaceAdminMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 4),
    _CudldpInterfaceAdminMode_Type()
)
cudldpInterfaceAdminMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpInterfaceAdminMode.setStatus("current")
if mibBuilder.loadTexts:
    cudldpInterfaceAdminMode.setDescription("Indicates the Administrative mode of Uni Direction Link Detection Protocol Feature configured on this interface. enable -- Uni Direction Link Detection Protocol is enabled on this interface. disable -- Uni Direction Link Detection Protocol is disabled on this interface. aggressive -- Uni Direction Link Detection protocol is enabled in aggressive mode on this interface. default -- Whether the Uni Directiona Link Detection protocol is enabled or not on this interface depends on the object value of cudldpGlobalMode.")


class _CudldpInterfaceOperMode_Type(Integer32):
    """Custom type cudldpInterfaceOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("aggressive", 3))
    )


_CudldpInterfaceOperMode_Type.__name__ = "Integer32"
_CudldpInterfaceOperMode_Object = MibTableColumn
cudldpInterfaceOperMode = _CudldpInterfaceOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 5),
    _CudldpInterfaceOperMode_Type()
)
cudldpInterfaceOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpInterfaceOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cudldpInterfaceOperMode.setDescription("Indicates the operational mode of Uni Direction Link Detection Protocol Feature on this interface.")
_CudldpIfFastHelloInterval_Type = Unsigned32
_CudldpIfFastHelloInterval_Object = MibTableColumn
cudldpIfFastHelloInterval = _CudldpIfFastHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 6),
    _CudldpIfFastHelloInterval_Type()
)
cudldpIfFastHelloInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpIfFastHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    cudldpIfFastHelloInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cudldpIfFastHelloInterval.setDescription("This object specifies the fast hello interval at which each port sends a hello packet to all of its neighbors at steady state. By setting this object to a positive value, this interface is enabled to send UDLD hello packet at a fast interval as specified by this object value. Setting this object to zero value, this interface is disabled to send UDLD hello packet at fast interval. Instead, the interface will send the UDLD hello packet at the interval as specified by cudldpHelloInterval object (or cudldpHelloIntervalExt if a platform supports cudldpHelloIntervalExt).")
_CudldpIfOperHelloInterval_Type = Unsigned32
_CudldpIfOperHelloInterval_Object = MibTableColumn
cudldpIfOperHelloInterval = _CudldpIfOperHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 7),
    _CudldpIfOperHelloInterval_Type()
)
cudldpIfOperHelloInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpIfOperHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    cudldpIfOperHelloInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cudldpIfOperHelloInterval.setDescription("This object indicates the operational interval value at which each port sends a hello packet to all of its neighbors at steady state.")


class _CudldpIfFastHelloOperStatus_Type(Integer32):
    """Custom type cudldpIfFastHelloOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("operational", 1),
          ("notOperational", 2))
    )


_CudldpIfFastHelloOperStatus_Type.__name__ = "Integer32"
_CudldpIfFastHelloOperStatus_Object = MibTableColumn
cudldpIfFastHelloOperStatus = _CudldpIfFastHelloOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 2, 1, 1, 8),
    _CudldpIfFastHelloOperStatus_Type()
)
cudldpIfFastHelloOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpIfFastHelloOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cudldpIfFastHelloOperStatus.setDescription("This object indicates the operational status of fast hello UDLD at this interface.")
_CudldpFastHello_ObjectIdentity = ObjectIdentity
cudldpFastHello = _CudldpFastHello_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 3)
)
_CudldpFastHelloErrorReportEnable_Type = TruthValue
_CudldpFastHelloErrorReportEnable_Object = MibScalar
cudldpFastHelloErrorReportEnable = _CudldpFastHelloErrorReportEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 3, 1),
    _CudldpFastHelloErrorReportEnable_Type()
)
cudldpFastHelloErrorReportEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cudldpFastHelloErrorReportEnable.setStatus("current")
if mibBuilder.loadTexts:
    cudldpFastHelloErrorReportEnable.setDescription("This object specifies whether error reporting is enabled or disabled when a fast hello UDLD link error is detected. 'true' specifies that when a fast hello UDLD link error is detected, the link remains in its current state and a cudldpFastHelloLinkFailRptNotification event will be triggered. 'false' specifies that when a fast hello UDLD link error is detected, the link will be automatically put in error-disable state and no error report will be generated.")
_CudldpFastHelloMaxPorts_Type = Unsigned32
_CudldpFastHelloMaxPorts_Object = MibScalar
cudldpFastHelloMaxPorts = _CudldpFastHelloMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 3, 2),
    _CudldpFastHelloMaxPorts_Type()
)
cudldpFastHelloMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpFastHelloMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    cudldpFastHelloMaxPorts.setDescription("This object indicates the maximum number of interfaces that fast hello UDLD can be enabled to run. When the value of cudldpFastHelloConfigPorts reaches this object value, enabling of fast hello UDLDP on additional interface will fail.")
_CudldpFastHelloConfigPorts_Type = Unsigned32
_CudldpFastHelloConfigPorts_Object = MibScalar
cudldpFastHelloConfigPorts = _CudldpFastHelloConfigPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 3, 3),
    _CudldpFastHelloConfigPorts_Type()
)
cudldpFastHelloConfigPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpFastHelloConfigPorts.setStatus("current")
if mibBuilder.loadTexts:
    cudldpFastHelloConfigPorts.setDescription("This object indicates the total number of interfaces that fast hello UDLD is currently enabled.")
_CudldpFastHelloOperationalPorts_Type = Unsigned32
_CudldpFastHelloOperationalPorts_Object = MibScalar
cudldpFastHelloOperationalPorts = _CudldpFastHelloOperationalPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 1, 3, 4),
    _CudldpFastHelloOperationalPorts_Type()
)
cudldpFastHelloOperationalPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cudldpFastHelloOperationalPorts.setStatus("current")
if mibBuilder.loadTexts:
    cudldpFastHelloOperationalPorts.setDescription("This object indicates the number of interfaces that fast hello UDLD is currently enabled and in operational state.")
_CiscoUdldpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoUdldpMIBConformance = _CiscoUdldpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3)
)
_CiscoUdldpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoUdldpMIBCompliances = _CiscoUdldpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 1)
)
_CiscoUdldpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoUdldpMIBGroups = _CiscoUdldpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2)
)

# Managed Objects groups

ciscoUdldpMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2, 1)
)
ciscoUdldpMIBGroup.setObjects(
      *(("CISCO-UDLDP-MIB", "cudldpGlobalEnable"),
        ("CISCO-UDLDP-MIB", "cudldpInterfaceEnable"),
        ("CISCO-UDLDP-MIB", "cudldpInterfaceOperStatus"))
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoUdldpMIBGroup.setDescription("A collection of objects for use with the Uni Direction Link Detection Protocol.")

ciscoUdldpAggreModeOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2, 2)
)
ciscoUdldpAggreModeOptionalGroup.setObjects(
      *(("CISCO-UDLDP-MIB", "cudldpInterfaceAggressiveMode"),
        ("CISCO-UDLDP-MIB", "cudldpHelloInterval"))
)
if mibBuilder.loadTexts:
    ciscoUdldpAggreModeOptionalGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoUdldpAggreModeOptionalGroup.setDescription("A collection of optional objects providing UDLDP aggressive mode configuration information.")

ciscoUdldpMIBGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2, 3)
)
ciscoUdldpMIBGroup2.setObjects(
      *(("CISCO-UDLDP-MIB", "cudldpGlobalMode"),
        ("CISCO-UDLDP-MIB", "cudldpInterfaceAdminMode"),
        ("CISCO-UDLDP-MIB", "cudldpInterfaceOperMode"),
        ("CISCO-UDLDP-MIB", "cudldpHelloInterval"),
        ("CISCO-UDLDP-MIB", "cudldpInterfaceOperStatus"))
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUdldpMIBGroup2.setDescription("A collection of objects providing Uni Direction Link Detection Protocol information.")

ciscoUdldpMIBGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2, 4)
)
ciscoUdldpMIBGroup3.setObjects(
    ("CISCO-UDLDP-MIB", "cudldpHelloIntervalExt")
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBGroup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUdldpMIBGroup3.setDescription("A collection of objects providing Uni Direction Link Detection Protocol information.")

ciscoUdldpFastHelloGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2, 5)
)
ciscoUdldpFastHelloGroup.setObjects(
      *(("CISCO-UDLDP-MIB", "cudldpIfFastHelloInterval"),
        ("CISCO-UDLDP-MIB", "cudldpIfOperHelloInterval"),
        ("CISCO-UDLDP-MIB", "cudldpIfFastHelloOperStatus"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloErrorReportEnable"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloLinkFailRptNotifEnable"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloStatusChangeNotifEnable"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloMaxPorts"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloConfigPorts"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloOperationalPorts"))
)
if mibBuilder.loadTexts:
    ciscoUdldpFastHelloGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUdldpFastHelloGroup.setDescription("A collection of objects which provides fast hello UDLD information in the device.")


# Notification objects

cudldpFastHelloLinkFailRptNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 0, 1)
)
cudldpFastHelloLinkFailRptNotification.setObjects(
    ("IF-MIB", "ifName")
)
if mibBuilder.loadTexts:
    cudldpFastHelloLinkFailRptNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cudldpFastHelloLinkFailRptNotification.setDescription("This notification is generated when UDLDP detects a link failure on a fast hello UDLD link and the value of cudldpFastHelloErrorReportEnable is 'true'. ifName identifies the interface where the link failure is detected.")

cudldpFastHelloStatusChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 0, 2)
)
cudldpFastHelloStatusChangeNotification.setObjects(
      *(("CISCO-UDLDP-MIB", "cudldpHelloInterval"),
        ("CISCO-UDLDP-MIB", "cudldpIfFastHelloInterval"),
        ("CISCO-UDLDP-MIB", "cudldpIfOperHelloInterval"),
        ("CISCO-UDLDP-MIB", "cudldpIfFastHelloOperStatus"),
        ("IF-MIB", "ifName"))
)
if mibBuilder.loadTexts:
    cudldpFastHelloStatusChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cudldpFastHelloStatusChangeNotification.setDescription("This notification is generated when there is a change in the value of cudldpIfFastHelloOperStatus object. cudldpHelloInterval provides the hello interval configured at the device level. cudldpIfFastHelloInterval provides the fast hello interval configured at the interface level. cudldpIfOperHelloInterval indicates the hello interval that is currently operational at this interface. cudldpIfFastHelloOperStatus indicates the operational status of UDLD fast hello at this interface. ifName identifies the interface that trigger the generation of this notification.")


# Notifications groups

ciscoUdldpFastHelloNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 2, 6)
)
ciscoUdldpFastHelloNotificationGroup.setObjects(
      *(("CISCO-UDLDP-MIB", "cudldpFastHelloLinkFailRptNotification"),
        ("CISCO-UDLDP-MIB", "cudldpFastHelloStatusChangeNotification"))
)
if mibBuilder.loadTexts:
    ciscoUdldpFastHelloNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpFastHelloNotificationGroup.setDescription("A collection of notifications which provides fast hello UDLD notifications support in the device.")


# Agent capabilities


# Module compliance

ciscoUdldpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 1, 1)
)
ciscoUdldpMIBCompliance.setObjects(
    ("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoUdldpMIBCompliance.setDescription("The compliance statement for the CISCO-UDLDP-MIB.")

ciscoUdldpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 1, 2)
)
ciscoUdldpMIBComplianceRev1.setObjects(
      *(("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup"),
        ("CISCO-UDLDP-MIB", "ciscoUdldpAggreModeOptionalGroup"))
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev1.setDescription("The compliance statement for the CISCO-UDLDP-MIB.")

ciscoUdldpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 1, 3)
)
ciscoUdldpMIBComplianceRev2.setObjects(
    ("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup2")
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev2.setDescription("The compliance statement for the CISCO-UDLDP-MIB.")

ciscoUdldpMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 1, 4)
)
ciscoUdldpMIBComplianceRev3.setObjects(
      *(("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup2"),
        ("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup3"))
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev3.setDescription("The compliance statement for the CISCO-UDLDP-MIB. This compliance statement is deprecated and superceded by ciscoUdldpMIBComplianceRev4.")

ciscoUdldpMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 118, 3, 1, 5)
)
ciscoUdldpMIBComplianceRev4.setObjects(
      *(("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup2"),
        ("CISCO-UDLDP-MIB", "ciscoUdldpMIBGroup3"),
        ("CISCO-UDLDP-MIB", "ciscoUdldpFastHelloGroup"),
        ("CISCO-UDLDP-MIB", "ciscoUdldpFastHelloNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpMIBComplianceRev4.setDescription("The compliance statement for the CISCO-UDLDP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-UDLDP-MIB",
    **{"ciscoUdldpMIB": ciscoUdldpMIB,
       "ciscoUdldpMIBNotifs": ciscoUdldpMIBNotifs,
       "cudldpFastHelloLinkFailRptNotification": cudldpFastHelloLinkFailRptNotification,
       "cudldpFastHelloStatusChangeNotification": cudldpFastHelloStatusChangeNotification,
       "ciscoUdldpMIBObjects": ciscoUdldpMIBObjects,
       "cudldpGlobal": cudldpGlobal,
       "cudldpGlobalEnable": cudldpGlobalEnable,
       "cudldpHelloInterval": cudldpHelloInterval,
       "cudldpGlobalMode": cudldpGlobalMode,
       "cudldpHelloIntervalExt": cudldpHelloIntervalExt,
       "cudldpFastHelloLinkFailRptNotifEnable": cudldpFastHelloLinkFailRptNotifEnable,
       "cudldpFastHelloStatusChangeNotifEnable": cudldpFastHelloStatusChangeNotifEnable,
       "cudldpInterface": cudldpInterface,
       "cudldpInterfaceTable": cudldpInterfaceTable,
       "cudldpInterfaceEntry": cudldpInterfaceEntry,
       "cudldpInterfaceEnable": cudldpInterfaceEnable,
       "cudldpInterfaceOperStatus": cudldpInterfaceOperStatus,
       "cudldpInterfaceAggressiveMode": cudldpInterfaceAggressiveMode,
       "cudldpInterfaceAdminMode": cudldpInterfaceAdminMode,
       "cudldpInterfaceOperMode": cudldpInterfaceOperMode,
       "cudldpIfFastHelloInterval": cudldpIfFastHelloInterval,
       "cudldpIfOperHelloInterval": cudldpIfOperHelloInterval,
       "cudldpIfFastHelloOperStatus": cudldpIfFastHelloOperStatus,
       "cudldpFastHello": cudldpFastHello,
       "cudldpFastHelloErrorReportEnable": cudldpFastHelloErrorReportEnable,
       "cudldpFastHelloMaxPorts": cudldpFastHelloMaxPorts,
       "cudldpFastHelloConfigPorts": cudldpFastHelloConfigPorts,
       "cudldpFastHelloOperationalPorts": cudldpFastHelloOperationalPorts,
       "ciscoUdldpMIBConformance": ciscoUdldpMIBConformance,
       "ciscoUdldpMIBCompliances": ciscoUdldpMIBCompliances,
       "ciscoUdldpMIBCompliance": ciscoUdldpMIBCompliance,
       "ciscoUdldpMIBComplianceRev1": ciscoUdldpMIBComplianceRev1,
       "ciscoUdldpMIBComplianceRev2": ciscoUdldpMIBComplianceRev2,
       "ciscoUdldpMIBComplianceRev3": ciscoUdldpMIBComplianceRev3,
       "ciscoUdldpMIBComplianceRev4": ciscoUdldpMIBComplianceRev4,
       "ciscoUdldpMIBGroups": ciscoUdldpMIBGroups,
       "ciscoUdldpMIBGroup": ciscoUdldpMIBGroup,
       "ciscoUdldpAggreModeOptionalGroup": ciscoUdldpAggreModeOptionalGroup,
       "ciscoUdldpMIBGroup2": ciscoUdldpMIBGroup2,
       "ciscoUdldpMIBGroup3": ciscoUdldpMIBGroup3,
       "ciscoUdldpFastHelloGroup": ciscoUdldpFastHelloGroup,
       "ciscoUdldpFastHelloNotificationGroup": ciscoUdldpFastHelloNotificationGroup}
)
