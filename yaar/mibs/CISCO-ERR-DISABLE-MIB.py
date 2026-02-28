# SNMP MIB module (CISCO-ERR-DISABLE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ERR-DISABLE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:33 2026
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

(VlanIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-PRIVATE-VLAN-MIB",
    "VlanIndexOrZero")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(TimeIntervalSec,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "TimeIntervalSec")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoErrDisableMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548)
)
if mibBuilder.loadTexts:
    ciscoErrDisableMIB.setRevisions(
        ("2019-11-28 00:00",
         "2016-06-02 00:00",
         "2013-04-23 00:00",
         "2010-10-19 00:00",
         "2009-03-23 00:00",
         "2008-04-07 00:00",
         "2006-05-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoErrDisableMIB.setLastUpdated("201911280000Z")
if mibBuilder.loadTexts:
    ciscoErrDisableMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoErrDisableMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoErrDisableMIB.setDescription("This MIB module provides the ability for a Network Management Station (NMS) to configure and monitor the error-disable feature via SNMP. The error-disable feature allows other software features running in a system to operationally disable a system entity upon detecting abnormal conditions. Examples of such a system entity include interfaces, a vlan configured in the system, or a VLAN allowed on specific layer 2 multi-vlan interface. More specific examples: a) When BPDU guard is enabled on an interface it is expected that no BPDU packets are received by the interface. If a BPDU packet is received, then the BPDU guard will operationally disable the interface. b) Users can configure a particular threshold of broadcast packets received on an interface. If the number of packets received exceeds the threshold, then storm-control will disable the interface. c) When unidirectional Link Detection (UDLD) detects a unidirectional link on an interface, it can disable the interface. d) On a trunk or a multi-vlan layer 2 port, if port-security detects violation on a particular vlan, then it can operationally disable that vlan on that port. The definition of 'abnormal condition' is under the control of features that make use of the error-disable feature to disable system entities. The error-disable feature supports the following configuration: 1) Whether software features can in fact use the error-disable feature upon detecting abnormal conditions. NOTE: Some software features will ALWAYS use the error-disable feature to disable entities upon detection of error. 2) Whether the system can attempt to automatically recover after a system entity has been disabled (e.g., A system can attempt to bring up a physical interface which had been disabled earlier) 3) If error recovery is possible, then the time interval to wait before the system starts the recovery attempt.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CErrDisableFeatureID(TextualConvention, Integer32):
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
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62)
        )
    )
    namedValues = NamedValues(
        *(("udld", 1),
          ("bpduGuard", 2),
          ("channelMisconfig", 3),
          ("pagpFlap", 4),
          ("dtpFlap", 5),
          ("linkFlap", 6),
          ("l2ptGuard", 7),
          ("dot1xSecurityViolation", 8),
          ("portSecurityViolation", 9),
          ("gbicInvalid", 10),
          ("dhcpRateLimit", 11),
          ("unicastFlood", 12),
          ("vmps", 13),
          ("stormControl", 14),
          ("inlinePower", 15),
          ("arpInspection", 16),
          ("portLoopback", 17),
          ("packetBuffer", 18),
          ("macLimit", 19),
          ("linkMonitorFailure", 20),
          ("oamRemoteFailure", 21),
          ("dot1adIncompEtype", 22),
          ("dot1adIncompTunnel", 23),
          ("sfpConfigMismatch", 24),
          ("communityLimit", 25),
          ("invalidPolicy", 26),
          ("lsGroup", 27),
          ("ekey", 28),
          ("portModeFailure", 29),
          ("pppoeIaRateLimit", 30),
          ("oamRemoteCriticalEvent", 31),
          ("oamRemoteDyingGasp", 32),
          ("oamRemoteLinkFault", 33),
          ("mvrp", 34),
          ("tranceiverIncomp", 35),
          ("other", 36),
          ("portReinitLimitReached", 37),
          ("adminRxBBCreditPerfBufIncomp", 38),
          ("ficonNotEnabled", 39),
          ("adminModeIncomp", 40),
          ("adminSpeedIncomp", 41),
          ("adminRxBBCreditIncomp", 42),
          ("adminRxBufSizeIncomp", 43),
          ("eppFailure", 44),
          ("osmEPortUp", 45),
          ("osmNonEPortUp", 46),
          ("udldUniDir", 47),
          ("udldTxRxLoop", 48),
          ("udldNeighbourMismatch", 49),
          ("udldEmptyEcho", 50),
          ("udldAggrasiveModeLinkFailed", 51),
          ("excessivePortInterrupts", 52),
          ("channelErrDisabled", 53),
          ("hwProgFailed", 54),
          ("internalHandshakeFailed", 55),
          ("stpInconsistencyOnVpcPeerLink", 56),
          ("stpPortStateFailure", 57),
          ("ipConflict", 58),
          ("multipleMSapIdsRcvd", 59),
          ("oneHundredPdusWithoutAck", 60),
          ("ipQosCompatCheckFailure", 61),
          ("loopDetect", 62))
    )

    if mibBuilder.loadTexts:
        description = "An integer-value assigned to various features/events that can error disable a system entity udld: Unidirectional Link Detection bpduGuard: Spanning Tree BPDU Guard feature that prevents processing BPDU packets on an access interface channelMisconfig: General Link Aggregation mis-configuration pagpFlap: Cisco's PAGP Link Aggregation protocol errors dtpFlap: Dynamic Trunking Protocol errors linkFlap: Link State flapping l2ptGuard: L2 Protocol Tunnel errors dot1xSecurityViolation: 802.1x authentication violations portSecurity: Port Security violations gbicInvalid: Invalid GBIC errors (examples include unsupported GBIC being inserted) dhcpRateLimit: DHCP snooping rate limit violation unicastFlood: Unicast Flooding threshold violations vmps: VLAN Membership Policy Server feature related errors stormControl: storm control (broadcast/multicast/unicast) threshold violations inlinePower: Errors in inline power arpInspection: Errors detected by Dynamic Arp Inspection (DAI) feature portLoopback: Interface Loopback Error packetBuffer: Packet Buffer Error macLimit: Errors detected by Mac Address Limit feature linkMonitorFailure: Link Monitoring failure oamRemoteFailure: Remote Failure detected by Ethernet OAM (Operations, Administration, and Maintenance) feature dot1adIncompEtype: 802.1ad Ether-type Incompatible errors dot1adIncompTunnel: 802.1ad Pdu Tunnel Incompatible errors sfpConfigMismatch: Mismatch on SFP configuration communityLimit: Vlan Community Limit violations invalidPolicy: QoS Policy violation lsGroup: Errors detected by Link State Group Tracking feature ekey: Errors detected by Error Key Mechanism portModeFailure: Port mode change failure pppoeIaRateLimit: Errors detected by PPPoE Intermediate Agent Rate Limit feature oamRemoteCriticalEvent: Ethernet OAM Remote Critical Event Failure oamRemoteDyingGasp: Ethernet OAM Remote Dying Gasp Failure oamRemoteLinkFault: Ethernet OAM Remote Link Fault Failure mvrp: Errors detected by Multiple VLAN Registration Protocol tranceiverIncomp: Tranceiver incompatible errors other: Any other feature not covered by enumerations listed here portReinitLimitReached: Port reinitialization limit reached adminRxBBCreditPerfBufIncomp: Incompatible admin port rxbbcredit performance buffers ficonNotEnabled: Ficon not enabled adminModeIncomp: Incompatible port admin mode adminSpeedIncomp: Incompatible port admin speed adminRxBBCreditIncomp: Incompatible admin port rxbbcredit adminRxBufSizeIncomp: Incompatible admin port rxbufsize eppFailure: EPP Failure osmEPortUp: First interface in this group is E osmNonEPortUp: Other interfaces in this group are not shut udldUniDir: Unidirectional UDLD detected udldTxRxLoop: UDLD Tx-Rx loop udldNeighbourMismatch: UDLD neighbor mismatch udldEmptyEcho: UDLD empty echo udldAggrasiveModeLinkFailed: UDLD detected link failure in aggressive mode excessivePortInterrupts: Error disabled due to excessive port interrupts channelErrDisabled: Channel error-disabled hwProgFailed: hardware programming failed internalHandshakeFailed: Internal handshake failure stpInconsistencyOnVpcPeerLink: STP inconsistency on VPC peer-link stpPortStateFailure: STP has set port state to failure ipConflict: Error disabled due to IP address conflict multipleMSapIdsRcvd: DCX Multiple MSAP IDs recieved for the port oneHundredPdusWithoutAck: DCX Recieved 100 PDUs without ACK ipQosCompatCheckFailure: IP Qos DCBXP compat check failed loopDetect: Loopdetection in the network"


# MIB Managed Objects in the order of their OIDs

_CiscoErrDisableMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoErrDisableMIBNotifs = _CiscoErrDisableMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 0)
)
_CErrDisableNotificationsPrefix_ObjectIdentity = ObjectIdentity
cErrDisableNotificationsPrefix = _CErrDisableNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 0, 1)
)
_CiscoErrDisableMIBObjects_ObjectIdentity = ObjectIdentity
ciscoErrDisableMIBObjects = _CiscoErrDisableMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1)
)
_CErrDisableGlobalObjects_ObjectIdentity = ObjectIdentity
cErrDisableGlobalObjects = _CErrDisableGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 1)
)
_CErrDisableRecoveryInterval_Type = TimeIntervalSec
_CErrDisableRecoveryInterval_Object = MibScalar
cErrDisableRecoveryInterval = _CErrDisableRecoveryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 1, 1),
    _CErrDisableRecoveryInterval_Type()
)
cErrDisableRecoveryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableRecoveryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableRecoveryInterval.setDescription("This object specifies the error-disable recovery time interval. When a system entity is operationally disabled upon detecting abnormal condition by a particular feature, the system waits for a period equal to this time interval, and then re-enable the entity if automatic recovery is enabled for the feature.")
_CErrDisableNotifEnable_Type = TruthValue
_CErrDisableNotifEnable_Object = MibScalar
cErrDisableNotifEnable = _CErrDisableNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 1, 2),
    _CErrDisableNotifEnable_Type()
)
cErrDisableNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableNotifEnable.setDescription("This object specifies whether cErrDisableInterfaceEvent and cErrDisableInterfaceEventRev1 notifications should be generated when a system entity is error-disabled.")
_CErrDisableNotifRate_Type = Unsigned32
_CErrDisableNotifRate_Object = MibScalar
cErrDisableNotifRate = _CErrDisableNotifRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 1, 3),
    _CErrDisableNotifRate_Type()
)
cErrDisableNotifRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableNotifRate.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableNotifRate.setUnits("Notification/Minute")
if mibBuilder.loadTexts:
    cErrDisableNotifRate.setDescription("The value of this object specifies the maximum number of error-disable notifications the device will generate per minute. A value of '0' specifies no limit and the device will generate a notification for each error-disable event.")
_CErrDisableFeatureObjects_ObjectIdentity = ObjectIdentity
cErrDisableFeatureObjects = _CErrDisableFeatureObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2)
)
_CErrDisableFeatureTable_Object = MibTable
cErrDisableFeatureTable = _CErrDisableFeatureTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cErrDisableFeatureTable.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureTable.setDescription("This table contains the error-disable related info for each feature employing the error-disable feature.")
_CErrDisableFeatureEntry_Object = MibTableRow
cErrDisableFeatureEntry = _CErrDisableFeatureEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1)
)
cErrDisableFeatureEntry.setIndexNames(
    (0, "CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureIndex"),
)
if mibBuilder.loadTexts:
    cErrDisableFeatureEntry.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureEntry.setDescription("An entry is created for each feature that employs the error-disable feature.")
_CErrDisableFeatureIndex_Type = CErrDisableFeatureID
_CErrDisableFeatureIndex_Object = MibTableColumn
cErrDisableFeatureIndex = _CErrDisableFeatureIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 1),
    _CErrDisableFeatureIndex_Type()
)
cErrDisableFeatureIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cErrDisableFeatureIndex.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureIndex.setDescription("This object uniquely identifies a feature that makes use of the error-disable feature.")


class _CErrDisableFeatureConfigurable_Type(Bits):
    """Custom type cErrDisableFeatureConfigurable based on Bits"""
    namedValues = NamedValues(
        *(("detectionEnable", 0),
          ("recoveryEnable", 1),
          ("recoveryInterval", 2),
          ("detectShutdownVlan", 3),
          ("flapControl", 4))
    )

_CErrDisableFeatureConfigurable_Type.__name__ = "Bits"
_CErrDisableFeatureConfigurable_Object = MibTableColumn
cErrDisableFeatureConfigurable = _CErrDisableFeatureConfigurable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 2),
    _CErrDisableFeatureConfigurable_Type()
)
cErrDisableFeatureConfigurable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cErrDisableFeatureConfigurable.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureConfigurable.setDescription("This object indicates whether the error-disable related configuration is configurable for this feature. If a bit is set to 1, then the corresponding error-disable configuration can be configured. 'detectionEnable' - indicates the error-disable detection can be enabled/disabled for this feature via cErrDisableFeatureDetectEnable. 'recoveryEnable' - indicates the error-disable recovery can be enabled/disabled for this feature via cErrDisableFeatureRecoveryEnable. 'recoveryInterval' - indicates the error-disable recovery Interval can be configured via cErrDisableFeatureRecoveryInterval. 'detectShutdownVlan' - indicates the error-disable detection shutdown vlan mode can be configured for this feature via cErrDisableFeatureDetectShutdownVlan. 'flapControl' - indicates the error-disable flap control can be configured via cErrDisableFeatureMaxFlapCount and cErrDisableFeatureFlapTimePeriod.")
_CErrDisableFeatureDetectEnable_Type = TruthValue
_CErrDisableFeatureDetectEnable_Object = MibTableColumn
cErrDisableFeatureDetectEnable = _CErrDisableFeatureDetectEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 3),
    _CErrDisableFeatureDetectEnable_Type()
)
cErrDisableFeatureDetectEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableFeatureDetectEnable.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureDetectEnable.setDescription("This object specifies whether the error-disable detection is enabled for the feature. Note: This object is read-write only for those features that are configurable, meaning: cErrDisableFeatureConfigurable.<featureIndex> has the first bit set to 1.")
_CErrDisableFeatureRecoveryEnable_Type = TruthValue
_CErrDisableFeatureRecoveryEnable_Object = MibTableColumn
cErrDisableFeatureRecoveryEnable = _CErrDisableFeatureRecoveryEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 4),
    _CErrDisableFeatureRecoveryEnable_Type()
)
cErrDisableFeatureRecoveryEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableFeatureRecoveryEnable.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureRecoveryEnable.setDescription("This object specifies whether the system can automatically recover a system entity that has been disabled by the feature.")
_CErrDisableFeatureRecoveryInterval_Type = TimeIntervalSec
_CErrDisableFeatureRecoveryInterval_Object = MibTableColumn
cErrDisableFeatureRecoveryInterval = _CErrDisableFeatureRecoveryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 5),
    _CErrDisableFeatureRecoveryInterval_Type()
)
cErrDisableFeatureRecoveryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableFeatureRecoveryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureRecoveryInterval.setDescription("This object specifies the error-recovery time interval that will be used by the system for any system entity that is error-disabled by this particular feature. If the value of this object is '0', then the device will use the value specified by the global configuration object cErrDisableRecoveryInterval.")
_CErrDisableFeatureDetectShutdownVlan_Type = TruthValue
_CErrDisableFeatureDetectShutdownVlan_Object = MibTableColumn
cErrDisableFeatureDetectShutdownVlan = _CErrDisableFeatureDetectShutdownVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 6),
    _CErrDisableFeatureDetectShutdownVlan_Type()
)
cErrDisableFeatureDetectShutdownVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableFeatureDetectShutdownVlan.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureDetectShutdownVlan.setDescription("This object specifies whether shutting down the violating VLAN on an interface is enabled or not. The value of 'true' indicates that shutting down the violating VLAN on an interface is enabled. The value of 'false' indicates that shutting down the violating VLAN on an interface is disabled.")
_CErrDisableFeatureMaxFlapCount_Type = Unsigned32
_CErrDisableFeatureMaxFlapCount_Object = MibTableColumn
cErrDisableFeatureMaxFlapCount = _CErrDisableFeatureMaxFlapCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 7),
    _CErrDisableFeatureMaxFlapCount_Type()
)
cErrDisableFeatureMaxFlapCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableFeatureMaxFlapCount.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureMaxFlapCount.setDescription("This object specifies the maximum number of flaps that are allowed to occur before setting to error disable state. A read-only value of zero indicates that no flap control is present.")
_CErrDisableFeatureFlapTimePeriod_Type = Unsigned32
_CErrDisableFeatureFlapTimePeriod_Object = MibTableColumn
cErrDisableFeatureFlapTimePeriod = _CErrDisableFeatureFlapTimePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 2, 1, 1, 8),
    _CErrDisableFeatureFlapTimePeriod_Type()
)
cErrDisableFeatureFlapTimePeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cErrDisableFeatureFlapTimePeriod.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableFeatureFlapTimePeriod.setDescription("This object specifies the period of time counting the number of flaps that are allowed before setting to error disable state. A read-only value of zero indicates that no flap control is present.")
_CErrDisableIfObjects_ObjectIdentity = ObjectIdentity
cErrDisableIfObjects = _CErrDisableIfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 3)
)
_CErrDisableIfStatusTable_Object = MibTable
cErrDisableIfStatusTable = _CErrDisableIfStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cErrDisableIfStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableIfStatusTable.setDescription("This table provides interface (port) specific error-disable status information. Each conceptual row provides status information about a {interface, vlan} disabled by a feature. On a trunk or multi-vlan access interface, a given vlan on the interface can be error-disabled. In this case, the row is indexed by the ifIndex for the interface and the vlan index corresponding to the vlan in question. If the interface is carrying only 1 vlan or the entire trunk interface is error-disabled (due to link flaps, for example) then the vlan index portion of the row index is 0.")
_CErrDisableIfStatusEntry_Object = MibTableRow
cErrDisableIfStatusEntry = _CErrDisableIfStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 3, 1, 1)
)
cErrDisableIfStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ERR-DISABLE-MIB", "cErrDisableIfStatusVlanIndex"),
)
if mibBuilder.loadTexts:
    cErrDisableIfStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableIfStatusEntry.setDescription("A collection of objects that specify the status of an error-disabled Interface or {interface, vlan}.")
_CErrDisableIfStatusVlanIndex_Type = VlanIndexOrZero
_CErrDisableIfStatusVlanIndex_Object = MibTableColumn
cErrDisableIfStatusVlanIndex = _CErrDisableIfStatusVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 3, 1, 1, 1),
    _CErrDisableIfStatusVlanIndex_Type()
)
cErrDisableIfStatusVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cErrDisableIfStatusVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableIfStatusVlanIndex.setDescription("This object specifies the vlan of the given interface that has been error-disabled. If the physical interface is error-disabled then the value of this object is 0.")
_CErrDisableIfStatusCause_Type = CErrDisableFeatureID
_CErrDisableIfStatusCause_Object = MibTableColumn
cErrDisableIfStatusCause = _CErrDisableIfStatusCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 3, 1, 1, 2),
    _CErrDisableIfStatusCause_Type()
)
cErrDisableIfStatusCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cErrDisableIfStatusCause.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableIfStatusCause.setDescription("This object specifies the feature/event that caused the {interface, vlan} (or the entire interface) to be error-disabled.")
_CErrDisableIfStatusTimeToRecover_Type = TimeIntervalSec
_CErrDisableIfStatusTimeToRecover_Object = MibTableColumn
cErrDisableIfStatusTimeToRecover = _CErrDisableIfStatusTimeToRecover_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 1, 3, 1, 1, 3),
    _CErrDisableIfStatusTimeToRecover_Type()
)
cErrDisableIfStatusTimeToRecover.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cErrDisableIfStatusTimeToRecover.setStatus("current")
if mibBuilder.loadTexts:
    cErrDisableIfStatusTimeToRecover.setDescription("Time left before the system attempts an automatic recovery of the interface or the vlan of the given interface. If no recovery is scheduled, then the value of this object is '0'.")
_CiscoErrDisableMIBConform_ObjectIdentity = ObjectIdentity
ciscoErrDisableMIBConform = _CiscoErrDisableMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2)
)
_CiscoErrDisableMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoErrDisableMIBCompliances = _CiscoErrDisableMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 1)
)
_CiscoErrDisableMIBGroups_ObjectIdentity = ObjectIdentity
ciscoErrDisableMIBGroups = _CiscoErrDisableMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2)
)

# Managed Objects groups

ciscoErrDisableGlobalCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 1)
)
ciscoErrDisableGlobalCfgGroup.setObjects(
    ("CISCO-ERR-DISABLE-MIB", "cErrDisableRecoveryInterval")
)
if mibBuilder.loadTexts:
    ciscoErrDisableGlobalCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErrDisableGlobalCfgGroup.setDescription("A collection of objects to configure error-disable functionality.")

ciscoErrDisableFeatureCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 2)
)
ciscoErrDisableFeatureCfgGroup.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureConfigurable"),
        ("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureDetectEnable"),
        ("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureRecoveryEnable"),
        ("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureRecoveryInterval"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableFeatureCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErrDisableFeatureCfgGroup.setDescription("A collection of objects to manage the configuration of the error-disable feature.")

ciscoErrDisableIfStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 3)
)
ciscoErrDisableIfStatusGroup.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "cErrDisableIfStatusCause"),
        ("CISCO-ERR-DISABLE-MIB", "cErrDisableIfStatusTimeToRecover"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableIfStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErrDisableIfStatusGroup.setDescription("A collection of error-disable interface status objects.")

ciscoErrDisableNotifCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 4)
)
ciscoErrDisableNotifCfgGroup.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "cErrDisableNotifEnable"),
        ("CISCO-ERR-DISABLE-MIB", "cErrDisableNotifRate"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableNotifCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErrDisableNotifCfgGroup.setDescription("A collection of objects to configure error-disable notifications.")

ciscoErrDisableShutdownVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 7)
)
ciscoErrDisableShutdownVlanGroup.setObjects(
    ("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureDetectShutdownVlan")
)
if mibBuilder.loadTexts:
    ciscoErrDisableShutdownVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErrDisableShutdownVlanGroup.setDescription("A collection of objects to manage the configuration of error-disable detection shutdown vlan mode.")

ciscoErrDisableFeatureFlapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 8)
)
ciscoErrDisableFeatureFlapGroup.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureMaxFlapCount"),
        ("CISCO-ERR-DISABLE-MIB", "cErrDisableFeatureFlapTimePeriod"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableFeatureFlapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErrDisableFeatureFlapGroup.setDescription("A collection of objects to manage the configuration of the error-disable flap control.")


# Notification objects

cErrDisableInterfaceEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 0, 1, 1)
)
cErrDisableInterfaceEvent.setObjects(
    ("CISCO-ERR-DISABLE-MIB", "cErrDisableIfStatusCause")
)
if mibBuilder.loadTexts:
    cErrDisableInterfaceEvent.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cErrDisableInterfaceEvent.setDescription("The cErrDisableInterfaceEvent is generated when an interface or {interface, vlan} is error-disabled by the feature specified in cErrDisableIfStatusCause. cErrDisableInterfaceEvent is deprecated and replaced by cErrDisableInterfaceEventRev1.")

cErrDisableInterfaceEventRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 0, 2)
)
cErrDisableInterfaceEventRev1.setObjects(
    ("CISCO-ERR-DISABLE-MIB", "cErrDisableIfStatusCause")
)
if mibBuilder.loadTexts:
    cErrDisableInterfaceEventRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cErrDisableInterfaceEventRev1.setDescription("The cErrDisableInterfaceEventRev1 is generated when an interface or {interface, vlan} is error-disabled by the feature specified in cErrDisableIfStatusCause. cErrDisableInterfaceEventRev1 deprecates cErrDisableInterfaceEvent to make it RFC 2578 compliant. According to section 8.5 of RFC 2578, the next to last sub-identifier in the name of any newly-defined notification must have the value zero.")


# Notifications groups

ciscoErrDisableNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 5)
)
ciscoErrDisableNotifGroup.setObjects(
    ("CISCO-ERR-DISABLE-MIB", "cErrDisableInterfaceEvent")
)
if mibBuilder.loadTexts:
    ciscoErrDisableNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoErrDisableNotifGroup.setDescription("A collection of error-disable notification objects.")

ciscoErrDisableNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 2, 6)
)
ciscoErrDisableNotifGroupRev1.setObjects(
    ("CISCO-ERR-DISABLE-MIB", "cErrDisableInterfaceEventRev1")
)
if mibBuilder.loadTexts:
    ciscoErrDisableNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoErrDisableNotifGroupRev1.setDescription("A collection of error-disable notification objects.")


# Agent capabilities


# Module compliance

ciscoErrDisableMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 1, 1)
)
ciscoErrDisableMIBCompliance.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableGlobalCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableFeatureCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableIfStatusGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableNotifCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoErrDisableMIBCompliance.setDescription("The compliance statement for the cisco errdisable MIB.")

ciscoErrDisableMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 1, 2)
)
ciscoErrDisableMIBComplianceRev1.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableGlobalCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableFeatureCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableIfStatusGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableNotifCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableNotifGroupRev1"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableShutdownVlanGroup"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoErrDisableMIBComplianceRev1.setDescription("The compliance statement for the cisco errdisable MIB.")

ciscoErrDisableMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 548, 2, 1, 3)
)
ciscoErrDisableMIBComplianceRev2.setObjects(
      *(("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableGlobalCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableFeatureCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableIfStatusGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableNotifCfgGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableNotifGroupRev1"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableShutdownVlanGroup"),
        ("CISCO-ERR-DISABLE-MIB", "ciscoErrDisableFeatureFlapGroup"))
)
if mibBuilder.loadTexts:
    ciscoErrDisableMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoErrDisableMIBComplianceRev2.setDescription("The compliance statement for the cisco errdisable MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ERR-DISABLE-MIB",
    **{"CErrDisableFeatureID": CErrDisableFeatureID,
       "ciscoErrDisableMIB": ciscoErrDisableMIB,
       "ciscoErrDisableMIBNotifs": ciscoErrDisableMIBNotifs,
       "cErrDisableNotificationsPrefix": cErrDisableNotificationsPrefix,
       "cErrDisableInterfaceEvent": cErrDisableInterfaceEvent,
       "cErrDisableInterfaceEventRev1": cErrDisableInterfaceEventRev1,
       "ciscoErrDisableMIBObjects": ciscoErrDisableMIBObjects,
       "cErrDisableGlobalObjects": cErrDisableGlobalObjects,
       "cErrDisableRecoveryInterval": cErrDisableRecoveryInterval,
       "cErrDisableNotifEnable": cErrDisableNotifEnable,
       "cErrDisableNotifRate": cErrDisableNotifRate,
       "cErrDisableFeatureObjects": cErrDisableFeatureObjects,
       "cErrDisableFeatureTable": cErrDisableFeatureTable,
       "cErrDisableFeatureEntry": cErrDisableFeatureEntry,
       "cErrDisableFeatureIndex": cErrDisableFeatureIndex,
       "cErrDisableFeatureConfigurable": cErrDisableFeatureConfigurable,
       "cErrDisableFeatureDetectEnable": cErrDisableFeatureDetectEnable,
       "cErrDisableFeatureRecoveryEnable": cErrDisableFeatureRecoveryEnable,
       "cErrDisableFeatureRecoveryInterval": cErrDisableFeatureRecoveryInterval,
       "cErrDisableFeatureDetectShutdownVlan": cErrDisableFeatureDetectShutdownVlan,
       "cErrDisableFeatureMaxFlapCount": cErrDisableFeatureMaxFlapCount,
       "cErrDisableFeatureFlapTimePeriod": cErrDisableFeatureFlapTimePeriod,
       "cErrDisableIfObjects": cErrDisableIfObjects,
       "cErrDisableIfStatusTable": cErrDisableIfStatusTable,
       "cErrDisableIfStatusEntry": cErrDisableIfStatusEntry,
       "cErrDisableIfStatusVlanIndex": cErrDisableIfStatusVlanIndex,
       "cErrDisableIfStatusCause": cErrDisableIfStatusCause,
       "cErrDisableIfStatusTimeToRecover": cErrDisableIfStatusTimeToRecover,
       "ciscoErrDisableMIBConform": ciscoErrDisableMIBConform,
       "ciscoErrDisableMIBCompliances": ciscoErrDisableMIBCompliances,
       "ciscoErrDisableMIBCompliance": ciscoErrDisableMIBCompliance,
       "ciscoErrDisableMIBComplianceRev1": ciscoErrDisableMIBComplianceRev1,
       "ciscoErrDisableMIBComplianceRev2": ciscoErrDisableMIBComplianceRev2,
       "ciscoErrDisableMIBGroups": ciscoErrDisableMIBGroups,
       "ciscoErrDisableGlobalCfgGroup": ciscoErrDisableGlobalCfgGroup,
       "ciscoErrDisableFeatureCfgGroup": ciscoErrDisableFeatureCfgGroup,
       "ciscoErrDisableIfStatusGroup": ciscoErrDisableIfStatusGroup,
       "ciscoErrDisableNotifCfgGroup": ciscoErrDisableNotifCfgGroup,
       "ciscoErrDisableNotifGroup": ciscoErrDisableNotifGroup,
       "ciscoErrDisableNotifGroupRev1": ciscoErrDisableNotifGroupRev1,
       "ciscoErrDisableShutdownVlanGroup": ciscoErrDisableShutdownVlanGroup,
       "ciscoErrDisableFeatureFlapGroup": ciscoErrDisableFeatureFlapGroup}
)
