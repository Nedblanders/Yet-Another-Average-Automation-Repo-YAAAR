# SNMP MIB module (CISCO-SWITCH-FABRIC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-FABRIC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:56 2026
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

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "entPhysicalIndex")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSwitchFabricMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803)
)
if mibBuilder.loadTexts:
    ciscoSwitchFabricMIB.setRevisions(
        ("2014-07-30 00:00",
         "2012-06-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSwitchFabricMIB.setLastUpdated("201407300000Z")
if mibBuilder.loadTexts:
    ciscoSwitchFabricMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchFabricMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchFabricMIB.setDescription("This MIB module defined managed objects that facilitates the management of switching fabric information in a Cisco switch.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CsfFabricLinkType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("qEngineFacingLcXbarLink", 2),
          ("fabricXbarLink", 3),
          ("fabricFacingLcXbarLink", 4),
          ("lcXbarInterLink", 5),
          ("fabricXbarInterLink", 6),
          ("centralXbarLink", 7))
    )

    if mibBuilder.loadTexts:
        description = "The type of fabric link. other - none of the following qEngineFacingLcXbarLink - queue engine facing linecard crossbar link fabricXbarLink - fabric module crossbar link fabricFacingLcXbarLink - fabric module facing linecard crossbar link lcXbarInterLink - linecard crossbar interlink fabricXbarInterLink - fabric module crossbar interlink centralXbarLink - central fabric link"


class CsfPercentOrMinusOne(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of a percent value. A value of -1 means that the percentage is not available."


# MIB Managed Objects in the order of their OIDs

_CiscoSwitchFabricMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSwitchFabricMIBNotifs = _CiscoSwitchFabricMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 0)
)
_CiscoSwitchFabricMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSwitchFabricMIBObjects = _CiscoSwitchFabricMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1)
)
_CsfFabricStatistics_ObjectIdentity = ObjectIdentity
csfFabricStatistics = _CsfFabricStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1)
)
_CsfFabricUtilTable_Object = MibTable
csfFabricUtilTable = _CsfFabricUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csfFabricUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilTable.setDescription("A table containing fabric utilization information.")
_CsfFabricUtilEntry_Object = MibTableRow
csfFabricUtilEntry = _CsfFabricUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1)
)
csfFabricUtilEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilLinkType"),
    (0, "CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilIndex"),
)
if mibBuilder.loadTexts:
    csfFabricUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilEntry.setDescription("A conceptual row containing the fabric utilization information for a particular type of traffic utilization of a fabric entity. An entry of this table is created if a traffic utilization on a fabric entity is detected by the managed system. An entry of this table is deleted when the removal of fabric entity.")
_CsfFabricUtilLinkType_Type = CsfFabricLinkType
_CsfFabricUtilLinkType_Object = MibTableColumn
csfFabricUtilLinkType = _CsfFabricUtilLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 1),
    _CsfFabricUtilLinkType_Type()
)
csfFabricUtilLinkType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csfFabricUtilLinkType.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilLinkType.setDescription("This object indicates the type of fabric link on which fabric traffic utilization is monitored.")
_CsfFabricUtilIndex_Type = Unsigned32
_CsfFabricUtilIndex_Object = MibTableColumn
csfFabricUtilIndex = _CsfFabricUtilIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 2),
    _CsfFabricUtilIndex_Type()
)
csfFabricUtilIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csfFabricUtilIndex.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilIndex.setDescription("This object indicates an arbitrary integer value which uniquely identifies the type of traffic utilization.")
_CsfFabricUtilDescr_Type = SnmpAdminString
_CsfFabricUtilDescr_Object = MibTableColumn
csfFabricUtilDescr = _CsfFabricUtilDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 3),
    _CsfFabricUtilDescr_Type()
)
csfFabricUtilDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilDescr.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilDescr.setDescription("This object indicates the human-readable description of the type of fabric traffic utilization.")
_CsfFabricUtilBandwidth_Type = Unsigned32
_CsfFabricUtilBandwidth_Object = MibTableColumn
csfFabricUtilBandwidth = _CsfFabricUtilBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 4),
    _CsfFabricUtilBandwidth_Type()
)
csfFabricUtilBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilBandwidth.setUnits("gigabits per second")
if mibBuilder.loadTexts:
    csfFabricUtilBandwidth.setDescription("This object indicates the bandwidth of the fabric link.")
_CsfFabricUtilIn_Type = CsfPercentOrMinusOne
_CsfFabricUtilIn_Object = MibTableColumn
csfFabricUtilIn = _CsfFabricUtilIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 5),
    _CsfFabricUtilIn_Type()
)
csfFabricUtilIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilIn.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilIn.setDescription("This object indicates the utilization on the fabric link input.")
_CsfFabricUtilInPeak_Type = CsfPercentOrMinusOne
_CsfFabricUtilInPeak_Object = MibTableColumn
csfFabricUtilInPeak = _CsfFabricUtilInPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 6),
    _CsfFabricUtilInPeak_Type()
)
csfFabricUtilInPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilInPeak.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilInPeak.setDescription("This object indicates the peak utilization on the fabric link input.")
_CsfFabricUtilInPeakTime_Type = DateAndTime
_CsfFabricUtilInPeakTime_Object = MibTableColumn
csfFabricUtilInPeakTime = _CsfFabricUtilInPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 7),
    _CsfFabricUtilInPeakTime_Type()
)
csfFabricUtilInPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilInPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilInPeakTime.setDescription("This object indicates the time of the most recent change in the corresponding instance value of csfFabricUtilInPeak. This object contains value 0x0000010100000000 when the corresponding instance value of csfFabricUtilInPeak is '0 or '-1'.")
_CsfFabricUtilOut_Type = CsfPercentOrMinusOne
_CsfFabricUtilOut_Object = MibTableColumn
csfFabricUtilOut = _CsfFabricUtilOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 8),
    _CsfFabricUtilOut_Type()
)
csfFabricUtilOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilOut.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilOut.setDescription("This object indicates the utilization on the fabric link output.")
_CsfFabricUtilOutPeak_Type = CsfPercentOrMinusOne
_CsfFabricUtilOutPeak_Object = MibTableColumn
csfFabricUtilOutPeak = _CsfFabricUtilOutPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 9),
    _CsfFabricUtilOutPeak_Type()
)
csfFabricUtilOutPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilOutPeak.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilOutPeak.setDescription("This object indicates the peak utilization on the fabric link output.")
_CsfFabricUtilOutPeakTime_Type = DateAndTime
_CsfFabricUtilOutPeakTime_Object = MibTableColumn
csfFabricUtilOutPeakTime = _CsfFabricUtilOutPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 1, 1, 1, 10),
    _CsfFabricUtilOutPeakTime_Type()
)
csfFabricUtilOutPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFabricUtilOutPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilOutPeakTime.setDescription("This object indicates the time of the most recent change in the corresponding instance value of csfFabricUtilOutPeak. This object contains value 0x0000010100000000 when the corresponding instance value of csfFabricUtilInPeak is '0 or '-1'.")
_CsfNotifsControl_ObjectIdentity = ObjectIdentity
csfNotifsControl = _CsfNotifsControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 2)
)
_CsfFabricCrcErrorNotifEnable_Type = TruthValue
_CsfFabricCrcErrorNotifEnable_Object = MibScalar
csfFabricCrcErrorNotifEnable = _CsfFabricCrcErrorNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 2, 1),
    _CsfFabricCrcErrorNotifEnable_Type()
)
csfFabricCrcErrorNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifEnable.setDescription("This object specifies whether the system generates the cfsFabricCrcErrorNotif. A value of 'false' will prevent cfsFabricCrcErrorNotif notifications from being generated by this system.")
_CsfNotifsOnlyInfo_ObjectIdentity = ObjectIdentity
csfNotifsOnlyInfo = _CsfNotifsOnlyInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 3)
)
_CsfFabricCrcErrorEntPhysicalIndex_Type = PhysicalIndex
_CsfFabricCrcErrorEntPhysicalIndex_Object = MibScalar
csfFabricCrcErrorEntPhysicalIndex = _CsfFabricCrcErrorEntPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 3, 1),
    _CsfFabricCrcErrorEntPhysicalIndex_Type()
)
csfFabricCrcErrorEntPhysicalIndex.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    csfFabricCrcErrorEntPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricCrcErrorEntPhysicalIndex.setDescription("This object indicates the entPhysicalIndex of the fabric entity on which fabric CRC error happens.")
_CsfFabricCrcErrorDescr_Type = SnmpAdminString
_CsfFabricCrcErrorDescr_Object = MibScalar
csfFabricCrcErrorDescr = _CsfFabricCrcErrorDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 1, 3, 2),
    _CsfFabricCrcErrorDescr_Type()
)
csfFabricCrcErrorDescr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    csfFabricCrcErrorDescr.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricCrcErrorDescr.setDescription("This object indicates the fabric CRC error description. A zero-length string indicates that the error description is not available.")
_CiscoSwitchFabricMIBConform_ObjectIdentity = ObjectIdentity
ciscoSwitchFabricMIBConform = _CiscoSwitchFabricMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2)
)
_CsfSwitchFabricMIBCompliances_ObjectIdentity = ObjectIdentity
csfSwitchFabricMIBCompliances = _CsfSwitchFabricMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 1)
)
_CsfSwitchFabricMIBGroups_ObjectIdentity = ObjectIdentity
csfSwitchFabricMIBGroups = _CsfSwitchFabricMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 2)
)

# Managed Objects groups

csfFabricUtilGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 2, 1)
)
csfFabricUtilGroup.setObjects(
      *(("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilDescr"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilBandwidth"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilIn"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilInPeak"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilInPeakTime"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilOut"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilOutPeak"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilOutPeakTime"))
)
if mibBuilder.loadTexts:
    csfFabricUtilGroup.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricUtilGroup.setDescription("A collection of objects providing the information about utilization on the fabric link.")

csfFabricCrcErrorNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 2, 2)
)
csfFabricCrcErrorNotifsControlGroup.setObjects(
    ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorNotifEnable")
)
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifsControlGroup.setDescription("A collection of objects providing notification control for csfFabricCrcErrorNotif.")

csfFabricCrcErrorNotifsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 2, 3)
)
csfFabricCrcErrorNotifsInfoGroup.setObjects(
      *(("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorEntPhysicalIndex"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorDescr"))
)
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifsInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifsInfoGroup.setDescription("A collection of object(s) providing the variable binding for csfFabricCrcErrorNotif.")


# Notification objects

csfFabricCrcErrorNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 0, 1)
)
csfFabricCrcErrorNotif.setObjects(
      *(("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorEntPhysicalIndex"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorDescr"))
)
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotif.setDescription("A cfsFabricCrcErrorNotif is generated when fabric CRC errors are detected by the managed system.")


# Notifications groups

csfFabricCrcErrorNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 2, 4)
)
csfFabricCrcErrorNotifsGroup.setObjects(
    ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorNotif")
)
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csfFabricCrcErrorNotifsGroup.setDescription("A collection of Fabric CRC Error notifications for CISCO-SWITCH-FABRIC-MIB.")


# Agent capabilities


# Module compliance

csfSwitchFabricMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 1, 1)
)
csfSwitchFabricMIBCompliance.setObjects(
    ("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilGroup")
)
if mibBuilder.loadTexts:
    csfSwitchFabricMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    csfSwitchFabricMIBCompliance.setDescription("The compliance statement for the CISCO-SWITCH-FABRIC-MIB.")

csfSwitchFabricMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 803, 2, 1, 2)
)
csfSwitchFabricMIBCompliance1.setObjects(
      *(("CISCO-SWITCH-FABRIC-MIB", "csfFabricUtilGroup"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorNotifsControlGroup"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorNotifsInfoGroup"),
        ("CISCO-SWITCH-FABRIC-MIB", "csfFabricCrcErrorNotifsGroup"))
)
if mibBuilder.loadTexts:
    csfSwitchFabricMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csfSwitchFabricMIBCompliance1.setDescription("The compliance statement for the CISCO-SWITCH-FABRIC-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-FABRIC-MIB",
    **{"CsfFabricLinkType": CsfFabricLinkType,
       "CsfPercentOrMinusOne": CsfPercentOrMinusOne,
       "ciscoSwitchFabricMIB": ciscoSwitchFabricMIB,
       "ciscoSwitchFabricMIBNotifs": ciscoSwitchFabricMIBNotifs,
       "csfFabricCrcErrorNotif": csfFabricCrcErrorNotif,
       "ciscoSwitchFabricMIBObjects": ciscoSwitchFabricMIBObjects,
       "csfFabricStatistics": csfFabricStatistics,
       "csfFabricUtilTable": csfFabricUtilTable,
       "csfFabricUtilEntry": csfFabricUtilEntry,
       "csfFabricUtilLinkType": csfFabricUtilLinkType,
       "csfFabricUtilIndex": csfFabricUtilIndex,
       "csfFabricUtilDescr": csfFabricUtilDescr,
       "csfFabricUtilBandwidth": csfFabricUtilBandwidth,
       "csfFabricUtilIn": csfFabricUtilIn,
       "csfFabricUtilInPeak": csfFabricUtilInPeak,
       "csfFabricUtilInPeakTime": csfFabricUtilInPeakTime,
       "csfFabricUtilOut": csfFabricUtilOut,
       "csfFabricUtilOutPeak": csfFabricUtilOutPeak,
       "csfFabricUtilOutPeakTime": csfFabricUtilOutPeakTime,
       "csfNotifsControl": csfNotifsControl,
       "csfFabricCrcErrorNotifEnable": csfFabricCrcErrorNotifEnable,
       "csfNotifsOnlyInfo": csfNotifsOnlyInfo,
       "csfFabricCrcErrorEntPhysicalIndex": csfFabricCrcErrorEntPhysicalIndex,
       "csfFabricCrcErrorDescr": csfFabricCrcErrorDescr,
       "ciscoSwitchFabricMIBConform": ciscoSwitchFabricMIBConform,
       "csfSwitchFabricMIBCompliances": csfSwitchFabricMIBCompliances,
       "csfSwitchFabricMIBCompliance": csfSwitchFabricMIBCompliance,
       "csfSwitchFabricMIBCompliance1": csfSwitchFabricMIBCompliance1,
       "csfSwitchFabricMIBGroups": csfSwitchFabricMIBGroups,
       "csfFabricUtilGroup": csfFabricUtilGroup,
       "csfFabricCrcErrorNotifsControlGroup": csfFabricCrcErrorNotifsControlGroup,
       "csfFabricCrcErrorNotifsInfoGroup": csfFabricCrcErrorNotifsInfoGroup,
       "csfFabricCrcErrorNotifsGroup": csfFabricCrcErrorNotifsGroup}
)
