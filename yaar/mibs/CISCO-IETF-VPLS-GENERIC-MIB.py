# SNMP MIB module (CISCO-IETF-VPLS-GENERIC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-VPLS-GENERIC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:25 2026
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

(CpwVcIndexType,) = mibBuilder.importSymbols(
    "CISCO-IETF-PW-TC-MIB",
    "CpwVcIndexType")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")

(VPNIdOrZero,) = mibBuilder.importSymbols(
    "VPN-TC-STD-MIB",
    "VPNIdOrZero")


# MODULE-IDENTITY

cvplsGenericMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 138)
)
if mibBuilder.loadTexts:
    cvplsGenericMIB.setRevisions(
        ("2007-10-22 12:00",)
    )
if mibBuilder.loadTexts:
    cvplsGenericMIB.setLastUpdated("200710221200Z")
if mibBuilder.loadTexts:
    cvplsGenericMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cvplsGenericMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l2vpn@cisco.com")
if mibBuilder.loadTexts:
    cvplsGenericMIB.setDescription("This MIB module contains generic managed object definitions for Virtual Private LAN Services as in [L2VPN-VPLS-LDP] and [L2VPN-VPLS-BGP] This MIB module enables the use of any underlying Pseudo Wire network. This MIB is based on the following IETF document. http://www.ietf.org/internet-drafts/draft-ietf-l2vpn-vpls-mib-00.txt")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CvplsNotifications_ObjectIdentity = ObjectIdentity
cvplsNotifications = _CvplsNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 0)
)
_CvplsObjects_ObjectIdentity = ObjectIdentity
cvplsObjects = _CvplsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1)
)
_CvplsConfigIndexNext_Type = Unsigned32
_CvplsConfigIndexNext_Object = MibScalar
cvplsConfigIndexNext = _CvplsConfigIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 1),
    _CvplsConfigIndexNext_Type()
)
cvplsConfigIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvplsConfigIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigIndexNext.setDescription("This object contains an appropriate value to be used for cvplsConfigIndex when creating entries in the cvplsConfigTable. The value 0 indicates that no unassigned entries are available. To obtain the value of cvplsConfigIndex for a new entry in the cvplsConfigTable, the manager issues a management protocol retrieval operation to obtain the current value of cvplsConfigIndex. After each retrieval operation, the agent should modify the value to reflect the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_CvplsConfigTable_Object = MibTable
cvplsConfigTable = _CvplsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2)
)
if mibBuilder.loadTexts:
    cvplsConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigTable.setDescription("This table specifies information for configuring and monitoring Virtual Private Lan Services(VPLS).")
_CvplsConfigEntry_Object = MibTableRow
cvplsConfigEntry = _CvplsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1)
)
cvplsConfigEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
)
if mibBuilder.loadTexts:
    cvplsConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigEntry.setDescription("A row in this table represents a Virtual Private Lan Service(VPLS) in a packet network. It is indexed by cvplsConfigIndex, which uniquely identifies a single VPLS. A row is created by the operator or by the agent if a VPLS service is created by non-SNMP application or due to autodiscovery process. None of the read-create objects values can be changed when cvplsConfigRowStatus is in the active(1) state. Changes are allowed when the cvplsConfigRowStatus is in notInService(2) or notReady(3) states only. If the operator needs to change one of the values for an active row the cvplsConfigRowStatus should be first changed to notInService(2), the objects may be changed now, and later to active(1) in order to re-initiate the signaling process with the new values in effect.")


class _CvplsConfigIndex_Type(Unsigned32):
    """Custom type cvplsConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvplsConfigIndex_Type.__name__ = "Unsigned32"
_CvplsConfigIndex_Object = MibTableColumn
cvplsConfigIndex = _CvplsConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 1),
    _CvplsConfigIndex_Type()
)
cvplsConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvplsConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigIndex.setDescription("Unique index for the conceptual row identifying a VPLS service.")


class _CvplsConfigName_Type(SnmpAdminString):
    """Custom type cvplsConfigName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CvplsConfigName_Type.__name__ = "SnmpAdminString"
_CvplsConfigName_Object = MibTableColumn
cvplsConfigName = _CvplsConfigName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 2),
    _CvplsConfigName_Type()
)
cvplsConfigName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigName.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigName.setDescription("A textual name of the VPLS. If there is no local name, or this object is otherwise not applicable, then this object MUST contain a zero-length octet string.")


class _CvplsConfigDescr_Type(SnmpAdminString):
    """Custom type cvplsConfigDescr based on SnmpAdminString"""
    defaultValue = OctetString("")


_CvplsConfigDescr_Type.__name__ = "SnmpAdminString"
_CvplsConfigDescr_Object = MibTableColumn
cvplsConfigDescr = _CvplsConfigDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 3),
    _CvplsConfigDescr_Type()
)
cvplsConfigDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigDescr.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigDescr.setDescription("A textual string containing information about the VPLS service. If there is no information for this VPLS service, then this object MUST contain a zero-length octet string.")


class _CvplsConfigAdminStatus_Type(Integer32):
    """Custom type cvplsConfigAdminStatus based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_CvplsConfigAdminStatus_Type.__name__ = "Integer32"
_CvplsConfigAdminStatus_Object = MibTableColumn
cvplsConfigAdminStatus = _CvplsConfigAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 4),
    _CvplsConfigAdminStatus_Type()
)
cvplsConfigAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigAdminStatus.setDescription("The desired administrative state of the VPLS service. If the administrative status of the Vpls service is changed to enable then this service is able to utilize the pseudo wire to perform the tasks of a VPLS service. The testing(3) state indicates that no operational packets can be passed.")


class _CvplsConfigMacLearning_Type(TruthValue):
    """Custom type cvplsConfigMacLearning based on TruthValue"""
    defaultValue = 1


_CvplsConfigMacLearning_Type.__name__ = "TruthValue"
_CvplsConfigMacLearning_Object = MibTableColumn
cvplsConfigMacLearning = _CvplsConfigMacLearning_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 6),
    _CvplsConfigMacLearning_Type()
)
cvplsConfigMacLearning.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigMacLearning.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigMacLearning.setDescription("This object specifies if MAC Learning is enabled in this service. If this object is true then Mac Learning is enabled. If false, then Mac Learning is disabled.")


class _CvplsConfigDiscardUnknownDest_Type(TruthValue):
    """Custom type cvplsConfigDiscardUnknownDest based on TruthValue"""
    defaultValue = 2


_CvplsConfigDiscardUnknownDest_Type.__name__ = "TruthValue"
_CvplsConfigDiscardUnknownDest_Object = MibTableColumn
cvplsConfigDiscardUnknownDest = _CvplsConfigDiscardUnknownDest_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 7),
    _CvplsConfigDiscardUnknownDest_Type()
)
cvplsConfigDiscardUnknownDest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigDiscardUnknownDest.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigDiscardUnknownDest.setDescription("If the value of this object is 'true', then frames received with an unknown destination MAC are discarded in this VPLS. If 'false', then the packets are processed.")


class _CvplsConfigMacAging_Type(TruthValue):
    """Custom type cvplsConfigMacAging based on TruthValue"""
    defaultValue = 1


_CvplsConfigMacAging_Type.__name__ = "TruthValue"
_CvplsConfigMacAging_Object = MibTableColumn
cvplsConfigMacAging = _CvplsConfigMacAging_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 8),
    _CvplsConfigMacAging_Type()
)
cvplsConfigMacAging.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigMacAging.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigMacAging.setDescription("If the value of this object is 'true' then the MAC aging process is enabled in this VPLS. If 'false', then the MAC aging process is disabled")


class _CvplsConfigFwdFullHighWatermark_Type(Unsigned32):
    """Custom type cvplsConfigFwdFullHighWatermark based on Unsigned32"""
    defaultValue = 95

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CvplsConfigFwdFullHighWatermark_Type.__name__ = "Unsigned32"
_CvplsConfigFwdFullHighWatermark_Object = MibTableColumn
cvplsConfigFwdFullHighWatermark = _CvplsConfigFwdFullHighWatermark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 10),
    _CvplsConfigFwdFullHighWatermark_Type()
)
cvplsConfigFwdFullHighWatermark.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigFwdFullHighWatermark.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigFwdFullHighWatermark.setUnits("percentage")
if mibBuilder.loadTexts:
    cvplsConfigFwdFullHighWatermark.setDescription("This object specifies the utilization of the forwarding database for this VPLS instance at which the cvplsFwdFullAlarmRaised notification will be sent.")


class _CvplsConfigFwdFullLowWatermark_Type(Unsigned32):
    """Custom type cvplsConfigFwdFullLowWatermark based on Unsigned32"""
    defaultValue = 90

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CvplsConfigFwdFullLowWatermark_Type.__name__ = "Unsigned32"
_CvplsConfigFwdFullLowWatermark_Object = MibTableColumn
cvplsConfigFwdFullLowWatermark = _CvplsConfigFwdFullLowWatermark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 11),
    _CvplsConfigFwdFullLowWatermark_Type()
)
cvplsConfigFwdFullLowWatermark.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigFwdFullLowWatermark.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigFwdFullLowWatermark.setUnits("percentage")
if mibBuilder.loadTexts:
    cvplsConfigFwdFullLowWatermark.setDescription("This object specifies the utilization of the forwarding database for this VPLS instance at which the cvplsFwdFullAlarmCleared notification will be sent.")
_CvplsConfigRowStatus_Type = RowStatus
_CvplsConfigRowStatus_Object = MibTableColumn
cvplsConfigRowStatus = _CvplsConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 12),
    _CvplsConfigRowStatus_Type()
)
cvplsConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigRowStatus.setDescription("For creating, modifying, and deleting this row. None of the read-create objects in the conceptual rows may be changed when this object is in the active(1) state.")


class _CvplsConfigMtu_Type(Unsigned32):
    """Custom type cvplsConfigMtu based on Unsigned32"""
    defaultValue = 1518

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(64, 1518),
    )


_CvplsConfigMtu_Type.__name__ = "Unsigned32"
_CvplsConfigMtu_Object = MibTableColumn
cvplsConfigMtu = _CvplsConfigMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 13),
    _CvplsConfigMtu_Type()
)
cvplsConfigMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigMtu.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigMtu.setDescription("The value of this object specifies the MTU of this vpls instance.")
_CvplsConfigVpnId_Type = VPNIdOrZero
_CvplsConfigVpnId_Object = MibTableColumn
cvplsConfigVpnId = _CvplsConfigVpnId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 14),
    _CvplsConfigVpnId_Type()
)
cvplsConfigVpnId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvplsConfigVpnId.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigVpnId.setDescription("This object indicates the IEEE 802-1990 VPN ID of the associated VPLS service.")


class _CvplsConfigServiceType_Type(Integer32):
    """Custom type cvplsConfigServiceType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vlan", 1),
          ("ethernet", 2))
    )


_CvplsConfigServiceType_Type.__name__ = "Integer32"
_CvplsConfigServiceType_Object = MibTableColumn
cvplsConfigServiceType = _CvplsConfigServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 15),
    _CvplsConfigServiceType_Type()
)
cvplsConfigServiceType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigServiceType.setDescription("The value of this object specifies the type of service emulated by this vpls instance.")


class _CvplsConfigStorageType_Type(StorageType):
    """Custom type cvplsConfigStorageType based on StorageType"""
    defaultValue = 2


_CvplsConfigStorageType_Type.__name__ = "StorageType"
_CvplsConfigStorageType_Object = MibTableColumn
cvplsConfigStorageType = _CvplsConfigStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 2, 1, 16),
    _CvplsConfigStorageType_Type()
)
cvplsConfigStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvplsConfigStorageType.setDescription("This variable indicates the storage type for this row.")
_CvplsStatusTable_Object = MibTable
cvplsStatusTable = _CvplsStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 3)
)
if mibBuilder.loadTexts:
    cvplsStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cvplsStatusTable.setDescription("This table provides information for monitoring Virtual Private Lan Services(VPLS).")
_CvplsStatusEntry_Object = MibTableRow
cvplsStatusEntry = _CvplsStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 3, 1)
)
cvplsStatusEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
)
if mibBuilder.loadTexts:
    cvplsStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvplsStatusEntry.setDescription("A row in this table represents a Virtual Private Lan Service(VPLS) in a packet network. It is indexed by cvplsConfigIndex, which uniquely identifies a single VPLS. A row in this table is automatically created by the agent when a VPLS service is configured.")


class _CvplsStatusOperStatus_Type(Integer32):
    """Custom type cvplsStatusOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 0),
          ("up", 1),
          ("down", 2))
    )


_CvplsStatusOperStatus_Type.__name__ = "Integer32"
_CvplsStatusOperStatus_Object = MibTableColumn
cvplsStatusOperStatus = _CvplsStatusOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 3, 1, 1),
    _CvplsStatusOperStatus_Type()
)
cvplsStatusOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvplsStatusOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvplsStatusOperStatus.setDescription("The current operational state of this VPLS Service.")
_CvplsStatusPeerCount_Type = Counter32
_CvplsStatusPeerCount_Object = MibTableColumn
cvplsStatusPeerCount = _CvplsStatusPeerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 3, 1, 2),
    _CvplsStatusPeerCount_Type()
)
cvplsStatusPeerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvplsStatusPeerCount.setStatus("current")
if mibBuilder.loadTexts:
    cvplsStatusPeerCount.setDescription("This object specifies the number of peers present in this vpls instance.")
_CvplsPwBindTable_Object = MibTable
cvplsPwBindTable = _CvplsPwBindTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4)
)
if mibBuilder.loadTexts:
    cvplsPwBindTable.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindTable.setDescription("This table provides an association between a VPLS service and the corresponding Pseudo Wires. A service can have more than one Pseudo Wire association. Pseudo Wires are defined in the pwTable")
_CvplsPwBindEntry_Object = MibTableRow
cvplsPwBindEntry = _CvplsPwBindEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4, 1)
)
cvplsPwBindEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindIndex"),
)
if mibBuilder.loadTexts:
    cvplsPwBindEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindEntry.setDescription("Each row represents an association between a VPLS instance and one or more Pseudo Wires defined in the pwTable. Each index is unique in describing an entry in this table. However both indexes are required to define the one to many association of service to pseudowire.")
_CvplsPwBindIndex_Type = CpwVcIndexType
_CvplsPwBindIndex_Object = MibTableColumn
cvplsPwBindIndex = _CvplsPwBindIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4, 1, 1),
    _CvplsPwBindIndex_Type()
)
cvplsPwBindIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvplsPwBindIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindIndex.setDescription("Secondary Index for the conceptual row identifying a pseudowire within the PwEntry which MUST match an entry from the PW-STD-MIB's PwTable which represents an already-provisioned pseudowire that is then associated with this VPLS instance.")


class _CvplsPwBindConfigType_Type(Integer32):
    """Custom type cvplsPwBindConfigType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("autodiscovery", 2))
    )


_CvplsPwBindConfigType_Type.__name__ = "Integer32"
_CvplsPwBindConfigType_Object = MibTableColumn
cvplsPwBindConfigType = _CvplsPwBindConfigType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4, 1, 2),
    _CvplsPwBindConfigType_Type()
)
cvplsPwBindConfigType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsPwBindConfigType.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindConfigType.setDescription("The value of this object indicates whether the Pseudo Wire binding was created manually or via autodiscovery. The value of this object must be specified when the row is created and cannot be changed while the row status is active(1)")


class _CvplsPwBindType_Type(Integer32):
    """Custom type cvplsPwBindType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("mesh", 1),
          ("spoke", 2))
    )


_CvplsPwBindType_Type.__name__ = "Integer32"
_CvplsPwBindType_Object = MibTableColumn
cvplsPwBindType = _CvplsPwBindType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4, 1, 3),
    _CvplsPwBindType_Type()
)
cvplsPwBindType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsPwBindType.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindType.setDescription("The value of this object indicates whether the Pseudo Wire binding is of type mesh or spoke. The value of this object must be specified when the row is created and cannot be changed while the row status is active(1)")
_CvplsPwBindRowStatus_Type = RowStatus
_CvplsPwBindRowStatus_Object = MibTableColumn
cvplsPwBindRowStatus = _CvplsPwBindRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4, 1, 4),
    _CvplsPwBindRowStatus_Type()
)
cvplsPwBindRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsPwBindRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindRowStatus.setDescription("For creating, modifying, and deleting this row. None of the read-create objects in the conceptual rows may be changed when this object is in the active(1) state")


class _CvplsPwBindStorageType_Type(StorageType):
    """Custom type cvplsPwBindStorageType based on StorageType"""
    defaultValue = 2


_CvplsPwBindStorageType_Type.__name__ = "StorageType"
_CvplsPwBindStorageType_Object = MibTableColumn
cvplsPwBindStorageType = _CvplsPwBindStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 4, 1, 5),
    _CvplsPwBindStorageType_Type()
)
cvplsPwBindStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsPwBindStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindStorageType.setDescription("This variable indicates the storage type for this row.")


class _CvplsStatusNotifEnable_Type(TruthValue):
    """Custom type cvplsStatusNotifEnable based on TruthValue"""
    defaultValue = 2


_CvplsStatusNotifEnable_Type.__name__ = "TruthValue"
_CvplsStatusNotifEnable_Object = MibScalar
cvplsStatusNotifEnable = _CvplsStatusNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 5),
    _CvplsStatusNotifEnable_Type()
)
cvplsStatusNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvplsStatusNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvplsStatusNotifEnable.setReference("See also [RFC3413] for explanation that notifications are under the ultimate control of the MIB module in this document.")
if mibBuilder.loadTexts:
    cvplsStatusNotifEnable.setDescription("If this object is set to true(1), then it enables the emission of cvplsStatusChanged notification; otherwise this notification is not emitted.")


class _CvplsNotificationMaxRate_Type(Unsigned32):
    """Custom type cvplsNotificationMaxRate based on Unsigned32"""
    defaultValue = 0


_CvplsNotificationMaxRate_Type.__name__ = "Unsigned32"
_CvplsNotificationMaxRate_Object = MibScalar
cvplsNotificationMaxRate = _CvplsNotificationMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 1, 6),
    _CvplsNotificationMaxRate_Type()
)
cvplsNotificationMaxRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvplsNotificationMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    cvplsNotificationMaxRate.setDescription("This object indicates the maximum number of notifications issued per second. If events occur more rapidly, the implementation may simply fail to emit these notifications during that period, or may queue them until an appropriate time. A value of 0 means no throttling is applied and events may be notified at the rate at which they occur.")
_CvplsConformance_ObjectIdentity = ObjectIdentity
cvplsConformance = _CvplsConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2)
)
_CvplsCompliances_ObjectIdentity = ObjectIdentity
cvplsCompliances = _CvplsCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 1)
)
_CvplsGroups_ObjectIdentity = ObjectIdentity
cvplsGroups = _CvplsGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 2)
)

# Managed Objects groups

cvplsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 2, 1)
)
cvplsGroup.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigName"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigDescr"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigAdminStatus"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigMacLearning"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigDiscardUnknownDest"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigMacAging"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigVpnId"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigFwdFullHighWatermark"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigFwdFullLowWatermark"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigRowStatus"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndexNext"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigMtu"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigServiceType"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigStorageType"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsStatusOperStatus"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsStatusPeerCount"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsStatusNotifEnable"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsNotificationMaxRate"))
)
if mibBuilder.loadTexts:
    cvplsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvplsGroup.setDescription("The group of objects supporting management of L2VPN VPLS services")

cvplsPwBindGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 2, 2)
)
cvplsPwBindGroup.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindConfigType"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindType"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindRowStatus"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindStorageType"))
)
if mibBuilder.loadTexts:
    cvplsPwBindGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvplsPwBindGroup.setDescription("The group of objects supporting management of Pseudo Wire (PW) Binding to VPLS.")


# Notification objects

cvplsStatusChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 0, 1)
)
cvplsStatusChanged.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigVpnId"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigAdminStatus"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsStatusOperStatus"))
)
if mibBuilder.loadTexts:
    cvplsStatusChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsStatusChanged.setDescription("The cvplsStatusChanged notification is generated when there is a change in the administrative or operating status of a VPLS service.")

cvplsFwdFullAlarmRaised = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 0, 2)
)
cvplsFwdFullAlarmRaised.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigVpnId"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigFwdFullHighWatermark"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigFwdFullLowWatermark"))
)
if mibBuilder.loadTexts:
    cvplsFwdFullAlarmRaised.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsFwdFullAlarmRaised.setDescription("The cvplsFwdFullAlarmRaised notification is generated when the utilization of the Forwarding database is above the value specified by cvplsConfigFwdFullHighWatermark.")

cvplsFwdFullAlarmCleared = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 0, 3)
)
cvplsFwdFullAlarmCleared.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigVpnId"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigFwdFullHighWatermark"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigFwdFullLowWatermark"))
)
if mibBuilder.loadTexts:
    cvplsFwdFullAlarmCleared.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsFwdFullAlarmCleared.setDescription("The cvplsFwdFullAlarmCleared notification is generated when the utilization of the Forwarding database is below the value specified by cvplsConfigFwdFullLowWatermark.")


# Notifications groups

cvplsNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 2, 3)
)
cvplsNotificationGroup.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsStatusChanged"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsFwdFullAlarmRaised"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsFwdFullAlarmCleared"))
)
if mibBuilder.loadTexts:
    cvplsNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsNotificationGroup.setDescription("The group of notifications supporting the Notifications generated for VPLS Services")


# Agent capabilities


# Module compliance

cvplsModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 1, 1)
)
cvplsModuleFullCompliance.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsGroup"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindGroup"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsNotificationGroup"))
)
if mibBuilder.loadTexts:
    cvplsModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsModuleFullCompliance.setDescription("Compliance requirement for implementations that provide full support for CISCO-IETF-VPLS-GENERIC-MIB. Such devices can then be monitored and configured using this MIB module.")

cvplsModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 138, 2, 1, 2)
)
cvplsModuleReadOnlyCompliance.setObjects(
      *(("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsGroup"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindGroup"),
        ("CISCO-IETF-VPLS-GENERIC-MIB", "cvplsNotificationGroup"))
)
if mibBuilder.loadTexts:
    cvplsModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsModuleReadOnlyCompliance.setDescription("Compliance requirement for implementations that only provide read-only support for CISCO-IETF-VPLS-GENERIC-MIB. Such devices can then be monitored but cannot be configured using this MIB modules.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-VPLS-GENERIC-MIB",
    **{"cvplsGenericMIB": cvplsGenericMIB,
       "cvplsNotifications": cvplsNotifications,
       "cvplsStatusChanged": cvplsStatusChanged,
       "cvplsFwdFullAlarmRaised": cvplsFwdFullAlarmRaised,
       "cvplsFwdFullAlarmCleared": cvplsFwdFullAlarmCleared,
       "cvplsObjects": cvplsObjects,
       "cvplsConfigIndexNext": cvplsConfigIndexNext,
       "cvplsConfigTable": cvplsConfigTable,
       "cvplsConfigEntry": cvplsConfigEntry,
       "cvplsConfigIndex": cvplsConfigIndex,
       "cvplsConfigName": cvplsConfigName,
       "cvplsConfigDescr": cvplsConfigDescr,
       "cvplsConfigAdminStatus": cvplsConfigAdminStatus,
       "cvplsConfigMacLearning": cvplsConfigMacLearning,
       "cvplsConfigDiscardUnknownDest": cvplsConfigDiscardUnknownDest,
       "cvplsConfigMacAging": cvplsConfigMacAging,
       "cvplsConfigFwdFullHighWatermark": cvplsConfigFwdFullHighWatermark,
       "cvplsConfigFwdFullLowWatermark": cvplsConfigFwdFullLowWatermark,
       "cvplsConfigRowStatus": cvplsConfigRowStatus,
       "cvplsConfigMtu": cvplsConfigMtu,
       "cvplsConfigVpnId": cvplsConfigVpnId,
       "cvplsConfigServiceType": cvplsConfigServiceType,
       "cvplsConfigStorageType": cvplsConfigStorageType,
       "cvplsStatusTable": cvplsStatusTable,
       "cvplsStatusEntry": cvplsStatusEntry,
       "cvplsStatusOperStatus": cvplsStatusOperStatus,
       "cvplsStatusPeerCount": cvplsStatusPeerCount,
       "cvplsPwBindTable": cvplsPwBindTable,
       "cvplsPwBindEntry": cvplsPwBindEntry,
       "cvplsPwBindIndex": cvplsPwBindIndex,
       "cvplsPwBindConfigType": cvplsPwBindConfigType,
       "cvplsPwBindType": cvplsPwBindType,
       "cvplsPwBindRowStatus": cvplsPwBindRowStatus,
       "cvplsPwBindStorageType": cvplsPwBindStorageType,
       "cvplsStatusNotifEnable": cvplsStatusNotifEnable,
       "cvplsNotificationMaxRate": cvplsNotificationMaxRate,
       "cvplsConformance": cvplsConformance,
       "cvplsCompliances": cvplsCompliances,
       "cvplsModuleFullCompliance": cvplsModuleFullCompliance,
       "cvplsModuleReadOnlyCompliance": cvplsModuleReadOnlyCompliance,
       "cvplsGroups": cvplsGroups,
       "cvplsGroup": cvplsGroup,
       "cvplsPwBindGroup": cvplsPwBindGroup,
       "cvplsNotificationGroup": cvplsNotificationGroup}
)
