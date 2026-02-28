# SNMP MIB module (CISCO-RF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:07 2026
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

(sysUpTime,) = mibBuilder.importSymbols(
    "SNMPv2-MIB",
    "sysUpTime")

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
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoRFMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176)
)
if mibBuilder.loadTexts:
    ciscoRFMIB.setRevisions(
        ("2023-07-13 00:00",
         "2005-09-01 00:00",
         "2004-04-01 00:00",
         "2004-02-04 00:00",
         "2003-10-02 00:00",
         "2002-01-07 00:00",
         "2001-07-20 00:00",
         "2001-06-26 00:00",
         "2001-04-03 09:45")
    )
if mibBuilder.loadTexts:
    ciscoRFMIB.setLastUpdated("202307130000Z")
if mibBuilder.loadTexts:
    ciscoRFMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRFMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-rf-mib@cisco.com")
if mibBuilder.loadTexts:
    ciscoRFMIB.setDescription("Added descriptions for enums 8 and 9 in RFSwactReasonType")


# Types definitions


# TEXTUAL-CONVENTIONS



class RFState(TextualConvention, Integer32):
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
              16)
        )
    )
    namedValues = NamedValues(
        *(("notKnown", 1),
          ("disabled", 2),
          ("initialization", 3),
          ("negotiation", 4),
          ("standbyCold", 5),
          ("standbyColdConfig", 6),
          ("standbyColdFileSys", 7),
          ("standbyColdBulk", 8),
          ("standbyHot", 9),
          ("activeFast", 10),
          ("activeDrain", 11),
          ("activePreconfig", 12),
          ("activePostconfig", 13),
          ("active", 14),
          ("activeExtraload", 15),
          ("activeHandback", 16))
    )

    if mibBuilder.loadTexts:
        description = "The current state of the RF subsystem. notKnown - state is unknown disabled - RF is not operational on this unit initialization - establish necessary system services negotiation - peer unit discovery and negotiation standbyCold - client notification on standby unit *standbyColdConfig - standby configuration is updated from active configuration *standbyColdFileSys - standby file system (FS) is updated from the active FS *standbyColdBulk - clients sync data from active to standby standbyHot - incremental client data sync continues. This unit is ready to take over activity. activeFast - call maintenance efforts during a SWACT activeDrain - client clean-up phase activePreconfig - unit is active but has not read its configuration activePostconfig - unit is active and is post-processing its configuration active - unit is active and processing calls activeExtraload - unit is active and processing calls for all feature boards in the system activeHandback - unit is active, processing calls and is in the process of handing some resources to the other unit in the system * Sub-state of 'standbyCold'"


class RFMode(TextualConvention, Integer32):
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("nonRedundant", 1),
          ("staticLoadShareNonRedundant", 2),
          ("dynamicLoadShareNonRedundant", 3),
          ("staticLoadShareRedundant", 4),
          ("dynamicLoadShareRedundant", 5),
          ("coldStandbyRedundant", 6),
          ("warmStandbyRedundant", 7),
          ("hotStandbyRedundant", 8))
    )

    if mibBuilder.loadTexts:
        description = "The characterization of the redundancy subsystem. nonRedundant - the system is not redundant. staticLoadShareNonRedundant - the system is *not* redundant but is load sharing. The load sharing is *not* based on operational load (i.e. number of calls, etc). dynamicLoadShareNonRedundant - the system is *not* redundant but is load sharing. Load sharing is based on operational load. staticLoadShareRedundant - the system is redundant and is load sharing. The load sharing is *not* based on operational load. dynamicLoadShareRedundant - the system is redundant and is load sharing. Load sharing is based on operational load. coldStandbyRedundant - the system is redundant but the redundant peer unit is not fully initialized and is not able to retain established calls. warmStandbyRedundant - the system is redundant and the redundant peer unit is immediately able to handle new calls. The redundant unit is unable to retain established calls. hotStandbyRedundant - the system is redundant and the redundant peer unit is able to 'instantaneously' retain established calls and immediately able to handle new calls."


class RFAction(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 0),
          ("reloadPeer", 1),
          ("reloadShelf", 2),
          ("switchActivity", 3),
          ("forceSwitchActivity", 4))
    )

    if mibBuilder.loadTexts:
        description = "Administrative commands to invoke in the RF subsystem. noAction - no action (do nothing) reloadPeer - reset the redundant peer unit reloadShelf - reset the entire shelf switchActivity - safely SWACT to peer unit and go standby forceSwitchActivity - switch activity; ignoring pre-conditions, system warnings and safety checks. When the value is set to 'noAction' no operation is performed. When read, the value 'noAction' is always returned."


class RFSwactReasonType(TextualConvention, Integer32):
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("unsupported", 1),
          ("none", 2),
          ("notKnown", 3),
          ("userInitiated", 4),
          ("userForced", 5),
          ("activeUnitFailed", 6),
          ("activeUnitRemoved", 7),
          ("activeGWdown", 8),
          ("activeRMIportdown", 9))
    )

    if mibBuilder.loadTexts:
        description = "Reason codes for the switch of activity from an active redundant unit to its standby peer unit. unsupported - the 'reason code' is an unsupported feature none - no SWACT has occurred notKnown - reason is unknown userInitiated - a safe, manual SWACT was initiated by user userForced - a manual SWACT was forced by user; ignoring pre-conditions, warnings and safety checks activeUnitFailed - active unit failure caused an auto SWACT activeUnitRemoved - active unit removal caused an auto SWACT activeGWdown - SWACT due to active losing gateway connectivity activeRMIportdown - SWACT due to RMI port going down on active"


class RFUnitIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "A unique identifier for Active/Standby unit."


class RFIssuState(TextualConvention, Integer32):
    status = "deprecated"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unset", 0),
          ("init", 1),
          ("loadVersion", 2),
          ("runVersion", 3),
          ("commitVersion", 4))
    )

    if mibBuilder.loadTexts:
        description = "ISSU state represents the current system state. unset - unset state; if the system is booted from tftp or from ROMMON such that the image is not the first in BOOT init - init state; the first ISSU state that the system will move to after the unset state, when the ISSU process has just been kicked off. The first CLI that is executed to make this happen is the loadversion CLI. loadVersion - Once the loadversion CLI has been executed, the state of the system is changed to reflect this, and this state is called the loadVersion state. The boot variable on the Standby is updated to point to the new image that the Standby needs to load and then it is reset. runVersion - runVersion state; When the system is in the loadversion state, the Active is running the old image and the Standby is running the new image. When the runversion CLI is executed, a switchover occurs, and the Standby running the new image takes over as the Active. The state of the system at this stage is updated to runversion. commitVersion - in the runversion state, the Active is running the new image, and the Standby is running the old image. When the user is satisfied with the functioning of the system, they execute the commitversion CLI, which will prepend the boot variable on the Standby with the new image, and then the Standby is reset. After this, the Standby comes up with the new image, and the state of the system is updated to reflect the commitVersion state."


class RFIssuStateRev1(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              3,
              4,
              6,
              7,
              9)
        )
    )
    namedValues = NamedValues(
        *(("init", 0),
          ("systemReset", 1),
          ("loadVersion", 3),
          ("loadVersionSwitchover", 4),
          ("runVersion", 6),
          ("runVersionSwitchover", 7),
          ("commitVersion", 9))
    )

    if mibBuilder.loadTexts:
        description = "ISSU state represents the current system state. init - This state represents the initial state of the system. The ISSU process is not running at this stage. The only CLI for ISSU process that can be executed in this state is the loadversion CLI. systemReset - If a system reset occurs, or the abortversion CLI is executed, the state of the system is pushed to this state. loadVersion - When the Standby signs in after the loadversion CLI is executed, the state of the system is changed to loadVersion. loadVersionSwitchover - If a switchover occurs in the loadVersion state, by the user, or because the Active crashes, the new state of the system will be loadVersionSwitchover. It is analogous to the runVersion state, except that the runversion CLI was not executed. runVersion - When the Standby signs in after executing the runversion CLI, the state of the system is changed to runVersion. runVersionSwitchover - if a switchover occurs while the system is in the runVersion state, the new state will be called runVersionSwitchover. It is analogous to the loadVersion state. commitVersion - When the Standby signs in after the commitversion CLI is executed, the state of the system is changed to commitVersion."


class RFClientStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("noStatus", 1),
          ("clientNotRedundant", 2),
          ("clientRedundancyInProgress", 3),
          ("clientRedundant", 4))
    )

    if mibBuilder.loadTexts:
        description = "The status of a RF client before, during and after switchover. noStatus - No status information is available for this client. clientNotRedundant - Client is active. But there is no redundancy to this client. This could be because there is no standby or the client cannot claim that the standby client can take over without losing data or traffic during a switchover. clientRedundancyInProgress - The client is trying to sync all data to standby and achieve redundancy. clientRedundant - The client is redundant and ready for switchover. The client can safely claim that there is no data or traffic loss if there is a switchover."


# MIB Managed Objects in the order of their OIDs

_CiscoRFMIBObjects_ObjectIdentity = ObjectIdentity
ciscoRFMIBObjects = _CiscoRFMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1)
)
_CRFStatus_ObjectIdentity = ObjectIdentity
cRFStatus = _CRFStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1)
)
_CRFStatusUnitId_Type = RFUnitIdentifier
_CRFStatusUnitId_Object = MibScalar
cRFStatusUnitId = _CRFStatusUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 1),
    _CRFStatusUnitId_Type()
)
cRFStatusUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusUnitId.setDescription("A unique identifier for this redundant unit. This identifier is implementation-specific but the method for selecting the id must remain consistent throughout the redundant system. Some example identifiers include: slot id, physical or logical entity id, or a unique id assigned internally by the RF subsystem.")
_CRFStatusUnitState_Type = RFState
_CRFStatusUnitState_Object = MibScalar
cRFStatusUnitState = _CRFStatusUnitState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 2),
    _CRFStatusUnitState_Type()
)
cRFStatusUnitState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusUnitState.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusUnitState.setDescription("The current state of RF on this unit.")
_CRFStatusPeerUnitId_Type = RFUnitIdentifier
_CRFStatusPeerUnitId_Object = MibScalar
cRFStatusPeerUnitId = _CRFStatusPeerUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 3),
    _CRFStatusPeerUnitId_Type()
)
cRFStatusPeerUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusPeerUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusPeerUnitId.setDescription("A unique identifier for the redundant peer unit. This identifier is implementation-specific but the method for selecting the id must remain consistent throughout the redundant system. Some example identifiers include: slot id, physical or logical entity id, or a unique id assigned internally by the RF subsystem.")
_CRFStatusPeerUnitState_Type = RFState
_CRFStatusPeerUnitState_Object = MibScalar
cRFStatusPeerUnitState = _CRFStatusPeerUnitState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 4),
    _CRFStatusPeerUnitState_Type()
)
cRFStatusPeerUnitState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusPeerUnitState.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusPeerUnitState.setDescription("The current state of RF on the peer unit.")
_CRFStatusPrimaryMode_Type = TruthValue
_CRFStatusPrimaryMode_Object = MibScalar
cRFStatusPrimaryMode = _CRFStatusPrimaryMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 5),
    _CRFStatusPrimaryMode_Type()
)
cRFStatusPrimaryMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusPrimaryMode.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusPrimaryMode.setDescription("Indicates whether this is the primary redundant unit or not. If this unit is the primary unit, this object is true. If this unit is the secondary unit, this object is false. Note that the terms 'primary/secondary' are not synonymous with the terms 'active/standby'. At any given time, the primary unit may be the active unit, or the primary unit may be the standby unit. Likewise, the secondary unit, at any given time, may be the active unit, or the secondary unit may be the standby unit. The primary unit is given a higher priority or precedence over the secondary unit. In a race condition (usually at initialization time) or any situation where the redundant units are unable to successfully negotiate activity between themselves, the primary unit will always become the active unit and the secondary unit will fall back to standby. Only one redundant unit can be the primary unit at any given time. The algorithm for determining the primary unit is system dependent, such as 'the redundant unit with the lower numeric unit id is always the primary unit.'")
_CRFStatusDuplexMode_Type = TruthValue
_CRFStatusDuplexMode_Object = MibScalar
cRFStatusDuplexMode = _CRFStatusDuplexMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 6),
    _CRFStatusDuplexMode_Type()
)
cRFStatusDuplexMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusDuplexMode.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusDuplexMode.setDescription("Indicates whether the redundant peer unit has been detected or not. If the redundant peer unit is detected, this object is true. If the redundant peer unit is not detected, this object is false.")
_CRFStatusManualSwactInhibit_Type = TruthValue
_CRFStatusManualSwactInhibit_Object = MibScalar
cRFStatusManualSwactInhibit = _CRFStatusManualSwactInhibit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 7),
    _CRFStatusManualSwactInhibit_Type()
)
cRFStatusManualSwactInhibit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusManualSwactInhibit.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusManualSwactInhibit.setDescription("Indicates whether a manual switch of activity is permitted. If a manual switch of activity is allowed, this object is false. If a manual switch of activity is not allowed, this object is true. Note that the value of this object is the inverse of the status of manual SWACTs. This object does not indicate whether a switch of activity is or has occurred. This object only indicates if the user-controllable capability is enabled or not. A switch of activity is the event in which the standby redundant unit becomes active and the previously active unit becomes standby.")
_CRFStatusLastSwactReasonCode_Type = RFSwactReasonType
_CRFStatusLastSwactReasonCode_Object = MibScalar
cRFStatusLastSwactReasonCode = _CRFStatusLastSwactReasonCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 8),
    _CRFStatusLastSwactReasonCode_Type()
)
cRFStatusLastSwactReasonCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusLastSwactReasonCode.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusLastSwactReasonCode.setDescription("The reason for the last switch of activity.")
_CRFStatusFailoverTime_Type = TimeStamp
_CRFStatusFailoverTime_Object = MibScalar
cRFStatusFailoverTime = _CRFStatusFailoverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 9),
    _CRFStatusFailoverTime_Type()
)
cRFStatusFailoverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusFailoverTime.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusFailoverTime.setDescription("The value of sysUpTime when the primary redundant unit took over as active. The value of this object will be 0 till the first switchover.")
_CRFStatusPeerStandByEntryTime_Type = TimeStamp
_CRFStatusPeerStandByEntryTime_Object = MibScalar
cRFStatusPeerStandByEntryTime = _CRFStatusPeerStandByEntryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 10),
    _CRFStatusPeerStandByEntryTime_Type()
)
cRFStatusPeerStandByEntryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusPeerStandByEntryTime.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusPeerStandByEntryTime.setDescription("The value of sysUpTime when the peer redundant unit entered the standbyHot state. The value will be 0 on system initialization.")
_CRFStatusRFModeCapsTable_Object = MibTable
cRFStatusRFModeCapsTable = _CRFStatusRFModeCapsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 11)
)
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsTable.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsTable.setDescription("This table containing a list of redundancy modes that can be supported on the device.")
_CRFStatusRFModeCapsEntry_Object = MibTableRow
cRFStatusRFModeCapsEntry = _CRFStatusRFModeCapsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 11, 1)
)
cRFStatusRFModeCapsEntry.setIndexNames(
    (0, "CISCO-RF-MIB", "cRFStatusRFModeCapsMode"),
)
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsEntry.setDescription("An entry containing the device implementation specific terminology associated with the redundancy mode that can be supported on the device.")
_CRFStatusRFModeCapsMode_Type = RFMode
_CRFStatusRFModeCapsMode_Object = MibTableColumn
cRFStatusRFModeCapsMode = _CRFStatusRFModeCapsMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 11, 1, 1),
    _CRFStatusRFModeCapsMode_Type()
)
cRFStatusRFModeCapsMode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsMode.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsMode.setDescription("The redundancy mode that can be supported on the device.")
_CRFStatusRFModeCapsModeDescr_Type = SnmpAdminString
_CRFStatusRFModeCapsModeDescr_Object = MibTableColumn
cRFStatusRFModeCapsModeDescr = _CRFStatusRFModeCapsModeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 11, 1, 2),
    _CRFStatusRFModeCapsModeDescr_Type()
)
cRFStatusRFModeCapsModeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsModeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFModeCapsModeDescr.setDescription("The description of the device implementation specific terminology associated with its supported redundancy mode.")
_CRFStatusIssuState_Type = RFIssuState
_CRFStatusIssuState_Object = MibScalar
cRFStatusIssuState = _CRFStatusIssuState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 12),
    _CRFStatusIssuState_Type()
)
cRFStatusIssuState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusIssuState.setStatus("deprecated")
if mibBuilder.loadTexts:
    cRFStatusIssuState.setDescription("The current ISSU state of the system.")
_CRFStatusIssuStateRev1_Type = RFIssuStateRev1
_CRFStatusIssuStateRev1_Object = MibScalar
cRFStatusIssuStateRev1 = _CRFStatusIssuStateRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 13),
    _CRFStatusIssuStateRev1_Type()
)
cRFStatusIssuStateRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusIssuStateRev1.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusIssuStateRev1.setDescription("The current ISSU state of the system.")
_CRFStatusIssuFromVersion_Type = SnmpAdminString
_CRFStatusIssuFromVersion_Object = MibScalar
cRFStatusIssuFromVersion = _CRFStatusIssuFromVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 14),
    _CRFStatusIssuFromVersion_Type()
)
cRFStatusIssuFromVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusIssuFromVersion.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusIssuFromVersion.setDescription("The IOS version from with the user is upgrading")
_CRFStatusIssuToVersion_Type = SnmpAdminString
_CRFStatusIssuToVersion_Object = MibScalar
cRFStatusIssuToVersion = _CRFStatusIssuToVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 1, 15),
    _CRFStatusIssuToVersion_Type()
)
cRFStatusIssuToVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusIssuToVersion.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusIssuToVersion.setDescription("The IOS version to with the user is upgrading")
_CRFCfg_ObjectIdentity = ObjectIdentity
cRFCfg = _CRFCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2)
)
_CRFCfgSplitMode_Type = TruthValue
_CRFCfgSplitMode_Object = MibScalar
cRFCfgSplitMode = _CRFCfgSplitMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 1),
    _CRFCfgSplitMode_Type()
)
cRFCfgSplitMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgSplitMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    cRFCfgSplitMode.setDescription("Indicates whether redundant units may communicate synchronization messages with each other. If communication is not permitted, this object is set to true. If communication is permitted, this object is set to false. In split mode (true), the active unit will not communicate with the standby unit. The standby unit progression will not occur. When split mode is disabled (false), the standby unit is reset to recover. Split mode (true) is useful for maintenance operations. ")
_CRFCfgKeepaliveThresh_Type = Unsigned32
_CRFCfgKeepaliveThresh_Object = MibScalar
cRFCfgKeepaliveThresh = _CRFCfgKeepaliveThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 2),
    _CRFCfgKeepaliveThresh_Type()
)
cRFCfgKeepaliveThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveThresh.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveThresh.setDescription("On platforms that support keep-alives, the keep-alive threshold value designates the number of lost keep-alives tolerated before a failure condition is declared. If this occurs, a SWACT notification is sent. On platforms that do not support keep-alives, this object has no purpose or effect.")
_CRFCfgKeepaliveThreshMin_Type = Unsigned32
_CRFCfgKeepaliveThreshMin_Object = MibScalar
cRFCfgKeepaliveThreshMin = _CRFCfgKeepaliveThreshMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 3),
    _CRFCfgKeepaliveThreshMin_Type()
)
cRFCfgKeepaliveThreshMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveThreshMin.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveThreshMin.setDescription("The minimum acceptable value for the cRFCfgKeepaliveThresh object.")
_CRFCfgKeepaliveThreshMax_Type = Unsigned32
_CRFCfgKeepaliveThreshMax_Object = MibScalar
cRFCfgKeepaliveThreshMax = _CRFCfgKeepaliveThreshMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 4),
    _CRFCfgKeepaliveThreshMax_Type()
)
cRFCfgKeepaliveThreshMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveThreshMax.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveThreshMax.setDescription("The maximum acceptable value for the cRFCfgKeepaliveThresh object.")
_CRFCfgKeepaliveTimer_Type = Unsigned32
_CRFCfgKeepaliveTimer_Object = MibScalar
cRFCfgKeepaliveTimer = _CRFCfgKeepaliveTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 5),
    _CRFCfgKeepaliveTimer_Type()
)
cRFCfgKeepaliveTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimer.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimer.setDescription("On platforms that support keep-alives, the keep-alive timer value is used to guard against lost keep-alives. The RF subsystem expects to receive a keep-alive within this period. If a keep-alive is not received within this time period, a SWACT notification is sent. On platforms that do not support keep-alives, this object has no purpose or effect.")
_CRFCfgKeepaliveTimerMin_Type = Unsigned32
_CRFCfgKeepaliveTimerMin_Object = MibScalar
cRFCfgKeepaliveTimerMin = _CRFCfgKeepaliveTimerMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 6),
    _CRFCfgKeepaliveTimerMin_Type()
)
cRFCfgKeepaliveTimerMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimerMin.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimerMin.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimerMin.setDescription("The minimum acceptable value for the cRFCfgKeepaliveTimer object.")
_CRFCfgKeepaliveTimerMax_Type = Unsigned32
_CRFCfgKeepaliveTimerMax_Object = MibScalar
cRFCfgKeepaliveTimerMax = _CRFCfgKeepaliveTimerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 7),
    _CRFCfgKeepaliveTimerMax_Type()
)
cRFCfgKeepaliveTimerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimerMax.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimerMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFCfgKeepaliveTimerMax.setDescription("The maximum acceptable value for the cRFCfgKeepaliveTimer object.")
_CRFCfgNotifTimer_Type = Unsigned32
_CRFCfgNotifTimer_Object = MibScalar
cRFCfgNotifTimer = _CRFCfgNotifTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 8),
    _CRFCfgNotifTimer_Type()
)
cRFCfgNotifTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgNotifTimer.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgNotifTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFCfgNotifTimer.setDescription("Note that the term 'notification' here refers to an RF notification and not an SNMP notification. As the standby unit progresses to the 'standbyHot' state, asynchronous messages are sent from the active unit to the standby unit which must then be acknowledged by the standby unit. If the active unit receives the acknowledgement during the time period specified by this object, progression proceeds as normal. If the timer expires and an acknowledgement was not received by the active unit, a switch of activity occurs.")
_CRFCfgNotifTimerMin_Type = Unsigned32
_CRFCfgNotifTimerMin_Object = MibScalar
cRFCfgNotifTimerMin = _CRFCfgNotifTimerMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 9),
    _CRFCfgNotifTimerMin_Type()
)
cRFCfgNotifTimerMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgNotifTimerMin.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgNotifTimerMin.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFCfgNotifTimerMin.setDescription("The minimum acceptable value for the cRFCfgNotifTimer object.")
_CRFCfgNotifTimerMax_Type = Unsigned32
_CRFCfgNotifTimerMax_Object = MibScalar
cRFCfgNotifTimerMax = _CRFCfgNotifTimerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 10),
    _CRFCfgNotifTimerMax_Type()
)
cRFCfgNotifTimerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgNotifTimerMax.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgNotifTimerMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFCfgNotifTimerMax.setDescription("The maximum acceptable value for the cRFCfgNotifTimer object.")
_CRFCfgAdminAction_Type = RFAction
_CRFCfgAdminAction_Object = MibScalar
cRFCfgAdminAction = _CRFCfgAdminAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 11),
    _CRFCfgAdminAction_Type()
)
cRFCfgAdminAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgAdminAction.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgAdminAction.setDescription("This variable is set to invoke RF subsystem action commands. The commands are useful for maintenance and software upgrade activities.")


class _CRFCfgNotifsEnabled_Type(TruthValue):
    """Custom type cRFCfgNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CRFCfgNotifsEnabled_Type.__name__ = "TruthValue"
_CRFCfgNotifsEnabled_Object = MibScalar
cRFCfgNotifsEnabled = _CRFCfgNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 12),
    _CRFCfgNotifsEnabled_Type()
)
cRFCfgNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgNotifsEnabled.setDescription("Allows enabling/disabling of RF subsystem notifications.")
_CRFCfgMaintenanceMode_Type = TruthValue
_CRFCfgMaintenanceMode_Object = MibScalar
cRFCfgMaintenanceMode = _CRFCfgMaintenanceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 13),
    _CRFCfgMaintenanceMode_Type()
)
cRFCfgMaintenanceMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgMaintenanceMode.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgMaintenanceMode.setDescription("Indicates whether redundant units may communicate synchronization messages with each other. If communication is not permitted, this object is set to 'true'. If communication is permitted, this object is set to 'false'. If the value of this object is 'true', the redundant system is considered to be in a maintenance mode of operation. If the value of this object is 'false', the redundant system is considered to be in a normal (non-maintenance) mode of operation. In maintenance mode (true), the active unit will not communicate with the standby unit. The standby unit progression will not occur. When maintenance mode is disabled (false), the standby unit is reset to recover. Maintenance mode (true) is useful for maintenance-type operations.")
_CRFCfgRedundancyMode_Type = RFMode
_CRFCfgRedundancyMode_Object = MibScalar
cRFCfgRedundancyMode = _CRFCfgRedundancyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 14),
    _CRFCfgRedundancyMode_Type()
)
cRFCfgRedundancyMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFCfgRedundancyMode.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgRedundancyMode.setDescription("Indicates the redundancy mode configured on the device.")
_CRFCfgRedundancyModeDescr_Type = SnmpAdminString
_CRFCfgRedundancyModeDescr_Object = MibScalar
cRFCfgRedundancyModeDescr = _CRFCfgRedundancyModeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 15),
    _CRFCfgRedundancyModeDescr_Type()
)
cRFCfgRedundancyModeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgRedundancyModeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgRedundancyModeDescr.setDescription("Further clarifies or describes the redundancy mode indicated by cRFCfgRedundancyMode. Implementation-specific terminology associated with the current redundancy mode may be presented here.")
_CRFCfgRedundancyOperMode_Type = RFMode
_CRFCfgRedundancyOperMode_Object = MibScalar
cRFCfgRedundancyOperMode = _CRFCfgRedundancyOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 2, 16),
    _CRFCfgRedundancyOperMode_Type()
)
cRFCfgRedundancyOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFCfgRedundancyOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cRFCfgRedundancyOperMode.setDescription("Indicate the operational redundancy mode of the device.")
_CRFHistory_ObjectIdentity = ObjectIdentity
cRFHistory = _CRFHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3)
)


class _CRFHistoryTableMaxLength_Type(Unsigned32):
    """Custom type cRFHistoryTableMaxLength based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 50),
    )


_CRFHistoryTableMaxLength_Type.__name__ = "Unsigned32"
_CRFHistoryTableMaxLength_Object = MibScalar
cRFHistoryTableMaxLength = _CRFHistoryTableMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 1),
    _CRFHistoryTableMaxLength_Type()
)
cRFHistoryTableMaxLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cRFHistoryTableMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistoryTableMaxLength.setDescription("Maximum number of entries permissible in the history table. A value of 0 will result in no history being maintained.")
_CRFHistorySwitchOverTable_Object = MibTable
cRFHistorySwitchOverTable = _CRFHistorySwitchOverTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cRFHistorySwitchOverTable.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistorySwitchOverTable.setDescription("A table that tracks the history of all switchovers that have occurred since system initialization. The maximum number of entries permissible in this table is defined by cRFHistoryTableMaxLength. When the number of entries in the table reaches the maximum limit, the next entry would replace the oldest existing entry in the table.")
_CRFHistorySwitchOverEntry_Object = MibTableRow
cRFHistorySwitchOverEntry = _CRFHistorySwitchOverEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2, 1)
)
cRFHistorySwitchOverEntry.setIndexNames(
    (0, "CISCO-RF-MIB", "cRFHistorySwitchOverIndex"),
)
if mibBuilder.loadTexts:
    cRFHistorySwitchOverEntry.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistorySwitchOverEntry.setDescription("The entries in this table contain the switchover information. Each entry in the table is indexed by cRFHistorySwitchOverIndex. The index wraps around to 1 after reaching the maximum value.")


class _CRFHistorySwitchOverIndex_Type(Unsigned32):
    """Custom type cRFHistorySwitchOverIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CRFHistorySwitchOverIndex_Type.__name__ = "Unsigned32"
_CRFHistorySwitchOverIndex_Object = MibTableColumn
cRFHistorySwitchOverIndex = _CRFHistorySwitchOverIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2, 1, 1),
    _CRFHistorySwitchOverIndex_Type()
)
cRFHistorySwitchOverIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cRFHistorySwitchOverIndex.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistorySwitchOverIndex.setDescription("A monotonically increasing integer for the purpose of indexing history table. After reaching maximum value, it wraps around to 1.")
_CRFHistoryPrevActiveUnitId_Type = RFUnitIdentifier
_CRFHistoryPrevActiveUnitId_Object = MibTableColumn
cRFHistoryPrevActiveUnitId = _CRFHistoryPrevActiveUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2, 1, 2),
    _CRFHistoryPrevActiveUnitId_Type()
)
cRFHistoryPrevActiveUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFHistoryPrevActiveUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistoryPrevActiveUnitId.setDescription("Indicates the primary redundant unit that went down.")
_CRFHistoryCurrActiveUnitId_Type = RFUnitIdentifier
_CRFHistoryCurrActiveUnitId_Object = MibTableColumn
cRFHistoryCurrActiveUnitId = _CRFHistoryCurrActiveUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2, 1, 3),
    _CRFHistoryCurrActiveUnitId_Type()
)
cRFHistoryCurrActiveUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFHistoryCurrActiveUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistoryCurrActiveUnitId.setDescription("Indicates the secondary redundant unit that took over as active.")
_CRFHistorySwitchOverReason_Type = RFSwactReasonType
_CRFHistorySwitchOverReason_Object = MibTableColumn
cRFHistorySwitchOverReason = _CRFHistorySwitchOverReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2, 1, 4),
    _CRFHistorySwitchOverReason_Type()
)
cRFHistorySwitchOverReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFHistorySwitchOverReason.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistorySwitchOverReason.setDescription("Indicates the reason for the switchover.")
_CRFHistorySwactTime_Type = DateAndTime
_CRFHistorySwactTime_Object = MibTableColumn
cRFHistorySwactTime = _CRFHistorySwactTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 2, 1, 5),
    _CRFHistorySwactTime_Type()
)
cRFHistorySwactTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFHistorySwactTime.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistorySwactTime.setDescription("Indicates the Date & Time when switchover occurred.")
_CRFHistoryColdStarts_Type = Counter32
_CRFHistoryColdStarts_Object = MibScalar
cRFHistoryColdStarts = _CRFHistoryColdStarts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 3),
    _CRFHistoryColdStarts_Type()
)
cRFHistoryColdStarts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFHistoryColdStarts.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistoryColdStarts.setDescription("Indicates the number of system cold starts. This includes the number of system cold starts due to switchover failure and the number of manual restarts.")
_CRFHistoryStandByAvailTime_Type = TimeInterval
_CRFHistoryStandByAvailTime_Object = MibScalar
cRFHistoryStandByAvailTime = _CRFHistoryStandByAvailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 3, 4),
    _CRFHistoryStandByAvailTime_Type()
)
cRFHistoryStandByAvailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFHistoryStandByAvailTime.setStatus("current")
if mibBuilder.loadTexts:
    cRFHistoryStandByAvailTime.setDescription("Indicates the cumulative time that a standby redundant unit has been available since last system initialization.")
_CRFClient_ObjectIdentity = ObjectIdentity
cRFClient = _CRFClient_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4)
)
_CRFStatusRFClientTable_Object = MibTable
cRFStatusRFClientTable = _CRFStatusRFClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cRFStatusRFClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientTable.setDescription("This table contains a list of RF clients that are registered on the device. RF clients are applications that have registered with the Redundancy Facility (RF) to receive RF events and notifications. The purpose of RF clients is to synchronize any relevant data with the standby unit.")
_CRFStatusRFClientEntry_Object = MibTableRow
cRFStatusRFClientEntry = _CRFStatusRFClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1, 1)
)
cRFStatusRFClientEntry.setIndexNames(
    (0, "CISCO-RF-MIB", "cRFStatusRFClientID"),
)
if mibBuilder.loadTexts:
    cRFStatusRFClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientEntry.setDescription("An entry containing information on various clients registered with the Redundancy Facility (RF). Entries in this table are always created by the system. An entry is created in this table when a redundancy aware application registers with the Redundancy Facility. The entry is destroyed when that application deregisters from the Redundancy Facility.")


class _CRFStatusRFClientID_Type(Unsigned32):
    """Custom type cRFStatusRFClientID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CRFStatusRFClientID_Type.__name__ = "Unsigned32"
_CRFStatusRFClientID_Object = MibTableColumn
cRFStatusRFClientID = _CRFStatusRFClientID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1, 1, 1),
    _CRFStatusRFClientID_Type()
)
cRFStatusRFClientID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cRFStatusRFClientID.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientID.setDescription("A unique identifier for the client which registered with the Redundancy Facility.")
_CRFStatusRFClientDescr_Type = SnmpAdminString
_CRFStatusRFClientDescr_Object = MibTableColumn
cRFStatusRFClientDescr = _CRFStatusRFClientDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1, 1, 2),
    _CRFStatusRFClientDescr_Type()
)
cRFStatusRFClientDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusRFClientDescr.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientDescr.setDescription("The description of the client which has registered with the Redundancy Facility.")
_CRFStatusRFClientSeq_Type = Unsigned32
_CRFStatusRFClientSeq_Object = MibTableColumn
cRFStatusRFClientSeq = _CRFStatusRFClientSeq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1, 1, 3),
    _CRFStatusRFClientSeq_Type()
)
cRFStatusRFClientSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusRFClientSeq.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientSeq.setDescription("The sequence number of the client. The system assigns the sequence numbers based on the order of registration of the Redundancy Facility clients. This is used for deciding order of RF events sent to clients.")
_CRFStatusRFClientRedTime_Type = Unsigned32
_CRFStatusRFClientRedTime_Object = MibTableColumn
cRFStatusRFClientRedTime = _CRFStatusRFClientRedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1, 1, 4),
    _CRFStatusRFClientRedTime_Type()
)
cRFStatusRFClientRedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusRFClientRedTime.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientRedTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cRFStatusRFClientRedTime.setDescription("Time taken for this client to become Redundant. This value is meaningful when the value of cRFStatusRFClientStatus is not 'noStatus'.")
_CRFStatusRFClientStatus_Type = RFClientStatus
_CRFStatusRFClientStatus_Object = MibTableColumn
cRFStatusRFClientStatus = _CRFStatusRFClientStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 1, 4, 1, 1, 5),
    _CRFStatusRFClientStatus_Type()
)
cRFStatusRFClientStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cRFStatusRFClientStatus.setStatus("current")
if mibBuilder.loadTexts:
    cRFStatusRFClientStatus.setDescription("This object provides the status of the Redundancy Facility client.")
_CiscoRFMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoRFMIBNotificationsPrefix = _CiscoRFMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 2)
)
_CiscoRFMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoRFMIBNotifications = _CiscoRFMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 2, 0)
)
_CiscoRFMIBConformance_ObjectIdentity = ObjectIdentity
ciscoRFMIBConformance = _CiscoRFMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3)
)
_CiscoRFMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoRFMIBCompliances = _CiscoRFMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1)
)
_CiscoRFMIBGroups_ObjectIdentity = ObjectIdentity
ciscoRFMIBGroups = _CiscoRFMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2)
)

# Managed Objects groups

ciscoRFStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 1)
)
ciscoRFStatusGroup.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusUnitId"),
        ("CISCO-RF-MIB", "cRFStatusUnitState"),
        ("CISCO-RF-MIB", "cRFStatusPeerUnitId"),
        ("CISCO-RF-MIB", "cRFStatusPeerUnitState"),
        ("CISCO-RF-MIB", "cRFStatusPrimaryMode"),
        ("CISCO-RF-MIB", "cRFStatusDuplexMode"),
        ("CISCO-RF-MIB", "cRFStatusManualSwactInhibit"),
        ("CISCO-RF-MIB", "cRFStatusLastSwactReasonCode"))
)
if mibBuilder.loadTexts:
    ciscoRFStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoRFStatusGroup.setDescription("The collection of global RF status objects.")

ciscoRFConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 2)
)
ciscoRFConfigGroup.setObjects(
      *(("CISCO-RF-MIB", "cRFCfgSplitMode"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveThresh"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveThreshMin"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveThreshMax"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveTimer"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveTimerMin"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveTimerMax"),
        ("CISCO-RF-MIB", "cRFCfgNotifTimer"),
        ("CISCO-RF-MIB", "cRFCfgNotifTimerMin"),
        ("CISCO-RF-MIB", "cRFCfgNotifTimerMax"),
        ("CISCO-RF-MIB", "cRFCfgAdminAction"),
        ("CISCO-RF-MIB", "cRFCfgNotifsEnabled"),
        ("CISCO-RF-MIB", "cRFCfgRedundancyMode"),
        ("CISCO-RF-MIB", "cRFCfgRedundancyModeDescr"))
)
if mibBuilder.loadTexts:
    ciscoRFConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoRFConfigGroup.setDescription("The collection of RF configuration objects.")

ciscoRFConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 4)
)
ciscoRFConfigGroupRev1.setObjects(
      *(("CISCO-RF-MIB", "cRFCfgKeepaliveThresh"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveThreshMin"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveThreshMax"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveTimer"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveTimerMin"),
        ("CISCO-RF-MIB", "cRFCfgKeepaliveTimerMax"),
        ("CISCO-RF-MIB", "cRFCfgNotifTimer"),
        ("CISCO-RF-MIB", "cRFCfgNotifTimerMin"),
        ("CISCO-RF-MIB", "cRFCfgNotifTimerMax"),
        ("CISCO-RF-MIB", "cRFCfgAdminAction"),
        ("CISCO-RF-MIB", "cRFCfgNotifsEnabled"),
        ("CISCO-RF-MIB", "cRFCfgMaintenanceMode"),
        ("CISCO-RF-MIB", "cRFCfgRedundancyMode"),
        ("CISCO-RF-MIB", "cRFCfgRedundancyModeDescr"))
)
if mibBuilder.loadTexts:
    ciscoRFConfigGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFConfigGroupRev1.setDescription("The collection of RF configuration objects.")

ciscoRFStatusGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 5)
)
ciscoRFStatusGroupRev1.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusUnitId"),
        ("CISCO-RF-MIB", "cRFStatusUnitState"),
        ("CISCO-RF-MIB", "cRFStatusPeerUnitId"),
        ("CISCO-RF-MIB", "cRFStatusPeerUnitState"),
        ("CISCO-RF-MIB", "cRFStatusPrimaryMode"),
        ("CISCO-RF-MIB", "cRFStatusDuplexMode"),
        ("CISCO-RF-MIB", "cRFStatusManualSwactInhibit"),
        ("CISCO-RF-MIB", "cRFStatusLastSwactReasonCode"),
        ("CISCO-RF-MIB", "cRFStatusFailoverTime"),
        ("CISCO-RF-MIB", "cRFStatusPeerStandByEntryTime"))
)
if mibBuilder.loadTexts:
    ciscoRFStatusGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFStatusGroupRev1.setDescription("The collection of global RF Status objects.")

ciscoRFHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 6)
)
ciscoRFHistoryGroup.setObjects(
      *(("CISCO-RF-MIB", "cRFHistoryPrevActiveUnitId"),
        ("CISCO-RF-MIB", "cRFHistoryCurrActiveUnitId"),
        ("CISCO-RF-MIB", "cRFHistorySwitchOverReason"),
        ("CISCO-RF-MIB", "cRFHistorySwactTime"),
        ("CISCO-RF-MIB", "cRFHistoryColdStarts"),
        ("CISCO-RF-MIB", "cRFHistoryStandByAvailTime"),
        ("CISCO-RF-MIB", "cRFHistoryTableMaxLength"))
)
if mibBuilder.loadTexts:
    ciscoRFHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFHistoryGroup.setDescription("The collection of RF History objects.")

ciscoRFConfigRFOperModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 7)
)
ciscoRFConfigRFOperModeGroup.setObjects(
    ("CISCO-RF-MIB", "cRFCfgRedundancyOperMode")
)
if mibBuilder.loadTexts:
    ciscoRFConfigRFOperModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFConfigRFOperModeGroup.setDescription("An optional group with a collection of objects providing the information of the operational redundancy mode on the device.")

ciscoRFStatusRFModeCapsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 8)
)
ciscoRFStatusRFModeCapsGroup.setObjects(
    ("CISCO-RF-MIB", "cRFStatusRFModeCapsModeDescr")
)
if mibBuilder.loadTexts:
    ciscoRFStatusRFModeCapsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFStatusRFModeCapsGroup.setDescription("An optional group with a collection of objects providing the information of redundancy mode capability on the device.")

ciscoRFIssuStateObjGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 11)
)
ciscoRFIssuStateObjGroup.setObjects(
    ("CISCO-RF-MIB", "cRFStatusIssuState")
)
if mibBuilder.loadTexts:
    ciscoRFIssuStateObjGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoRFIssuStateObjGroup.setDescription("An optional group with a collection of objects providing the information on the current ISSU state of the system.")

ciscoRFIssuStateObjGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 12)
)
ciscoRFIssuStateObjGroupRev1.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusIssuStateRev1"),
        ("CISCO-RF-MIB", "cRFStatusIssuFromVersion"),
        ("CISCO-RF-MIB", "cRFStatusIssuToVersion"))
)
if mibBuilder.loadTexts:
    ciscoRFIssuStateObjGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFIssuStateObjGroupRev1.setDescription("An optional group with a collection of objects providing the information on the current ISSU state of the system.")

ciscoRFStatusClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 13)
)
ciscoRFStatusClientGroup.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusRFClientDescr"),
        ("CISCO-RF-MIB", "cRFStatusRFClientSeq"),
        ("CISCO-RF-MIB", "cRFStatusRFClientRedTime"),
        ("CISCO-RF-MIB", "cRFStatusRFClientStatus"))
)
if mibBuilder.loadTexts:
    ciscoRFStatusClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRFStatusClientGroup.setDescription("A group of objects providing information regarding the various clients registered with the RF.")


# Notification objects

ciscoRFSwactNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 2, 0, 1)
)
ciscoRFSwactNotif.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusUnitId"),
        ("SNMPv2-MIB", "sysUpTime"),
        ("CISCO-RF-MIB", "cRFStatusLastSwactReasonCode"))
)
if mibBuilder.loadTexts:
    ciscoRFSwactNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFSwactNotif.setDescription("A SWACT notification is sent by the newly active redundant unit whenever a switch of activity occurs. In the case where a SWACT event may be indistinguishable from a reset event, a network management station should use this notification to differentiate the activity. sysUpTime is the same sysUpTime defined in the RFC-1213 MIB.")

ciscoRFProgressionNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 2, 0, 2)
)
ciscoRFProgressionNotif.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusUnitId"),
        ("CISCO-RF-MIB", "cRFStatusUnitState"),
        ("CISCO-RF-MIB", "cRFStatusPeerUnitId"),
        ("CISCO-RF-MIB", "cRFStatusPeerUnitState"))
)
if mibBuilder.loadTexts:
    ciscoRFProgressionNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFProgressionNotif.setDescription("A progression notification is sent by the active redundant unit whenever its RF state changes or the RF state of the peer unit changes. To avoid a flurry of notifications for all state transitions, notifications will only be sent for transitions to the following RF states: disabled (for the peer state) standbyCold standbyHot active activeExtraload")

ciscoRFIssuStateNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 2, 0, 3)
)
ciscoRFIssuStateNotif.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusUnitId"),
        ("CISCO-RF-MIB", "cRFStatusUnitState"),
        ("CISCO-RF-MIB", "cRFStatusIssuState"))
)
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotif.setDescription("An ISSU notification to indicate the new state of the system.")

ciscoRFIssuStateNotifRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 2, 0, 4)
)
ciscoRFIssuStateNotifRev1.setObjects(
      *(("CISCO-RF-MIB", "cRFStatusIssuStateRev1"),
        ("CISCO-RF-MIB", "cRFStatusIssuFromVersion"),
        ("CISCO-RF-MIB", "cRFStatusIssuToVersion"),
        ("CISCO-RF-MIB", "cRFStatusLastSwactReasonCode"))
)
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotifRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotifRev1.setDescription("An ISSU notification to indicate the new state of the system.")


# Notifications groups

ciscoRFNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 3)
)
ciscoRFNotifGroup.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFSwactNotif"),
        ("CISCO-RF-MIB", "ciscoRFProgressionNotif"))
)
if mibBuilder.loadTexts:
    ciscoRFNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFNotifGroup.setDescription("The collection of notifications used to indicate RF state information.")

ciscoRFIssuStateNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 9)
)
ciscoRFIssuStateNotifGroup.setObjects(
    ("CISCO-RF-MIB", "ciscoRFIssuStateNotif")
)
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotifGroup.setDescription("The collection of notifications used to indicate ISSU state of the system.")

ciscoRFIssuStateNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 2, 10)
)
ciscoRFIssuStateNotifGroupRev1.setObjects(
    ("CISCO-RF-MIB", "ciscoRFIssuStateNotifRev1")
)
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFIssuStateNotifGroupRev1.setDescription("The collection of notifications used to indicate ISSU state of the system.")


# Agent capabilities


# Module compliance

ciscoRFMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1, 1)
)
ciscoRFMIBCompliance.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFStatusGroup"),
        ("CISCO-RF-MIB", "ciscoRFConfigGroup"),
        ("CISCO-RF-MIB", "ciscoRFNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoRFMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco RF MIB.")

ciscoRFMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1, 2)
)
ciscoRFMIBComplianceRev1.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFStatusGroup"),
        ("CISCO-RF-MIB", "ciscoRFConfigGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco RF MIB")

ciscoRFMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1, 3)
)
ciscoRFMIBComplianceRev2.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFStatusGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFConfigGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFNotifGroup"),
        ("CISCO-RF-MIB", "ciscoRFHistoryGroup"))
)
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco RF MIB.")

ciscoRFMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1, 4)
)
ciscoRFMIBComplianceRev3.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFStatusGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFConfigGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFNotifGroup"),
        ("CISCO-RF-MIB", "ciscoRFHistoryGroup"),
        ("CISCO-RF-MIB", "ciscoRFConfigRFOperModeGroup"),
        ("CISCO-RF-MIB", "ciscoRFStatusRFModeCapsGroup"),
        ("CISCO-RF-MIB", "ciscoRFIssuStateNotifGroup"),
        ("CISCO-RF-MIB", "ciscoRFIssuStateObjGroup"))
)
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco RF MIB.")

ciscoRFMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1, 5)
)
ciscoRFMIBComplianceRev4.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFStatusGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFConfigGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFNotifGroup"),
        ("CISCO-RF-MIB", "ciscoRFHistoryGroup"),
        ("CISCO-RF-MIB", "ciscoRFConfigRFOperModeGroup"),
        ("CISCO-RF-MIB", "ciscoRFStatusRFModeCapsGroup"),
        ("CISCO-RF-MIB", "ciscoRFIssuStateNotifGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFIssuStateObjGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco RF MIB.")

ciscoRFMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 176, 3, 1, 6)
)
ciscoRFMIBComplianceRev5.setObjects(
      *(("CISCO-RF-MIB", "ciscoRFStatusGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFConfigGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFNotifGroup"),
        ("CISCO-RF-MIB", "ciscoRFHistoryGroup"),
        ("CISCO-RF-MIB", "ciscoRFConfigRFOperModeGroup"),
        ("CISCO-RF-MIB", "ciscoRFStatusRFModeCapsGroup"),
        ("CISCO-RF-MIB", "ciscoRFIssuStateNotifGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFIssuStateObjGroupRev1"),
        ("CISCO-RF-MIB", "ciscoRFStatusClientGroup"))
)
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco RF MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RF-MIB",
    **{"RFState": RFState,
       "RFMode": RFMode,
       "RFAction": RFAction,
       "RFSwactReasonType": RFSwactReasonType,
       "RFUnitIdentifier": RFUnitIdentifier,
       "RFIssuState": RFIssuState,
       "RFIssuStateRev1": RFIssuStateRev1,
       "RFClientStatus": RFClientStatus,
       "ciscoRFMIB": ciscoRFMIB,
       "ciscoRFMIBObjects": ciscoRFMIBObjects,
       "cRFStatus": cRFStatus,
       "cRFStatusUnitId": cRFStatusUnitId,
       "cRFStatusUnitState": cRFStatusUnitState,
       "cRFStatusPeerUnitId": cRFStatusPeerUnitId,
       "cRFStatusPeerUnitState": cRFStatusPeerUnitState,
       "cRFStatusPrimaryMode": cRFStatusPrimaryMode,
       "cRFStatusDuplexMode": cRFStatusDuplexMode,
       "cRFStatusManualSwactInhibit": cRFStatusManualSwactInhibit,
       "cRFStatusLastSwactReasonCode": cRFStatusLastSwactReasonCode,
       "cRFStatusFailoverTime": cRFStatusFailoverTime,
       "cRFStatusPeerStandByEntryTime": cRFStatusPeerStandByEntryTime,
       "cRFStatusRFModeCapsTable": cRFStatusRFModeCapsTable,
       "cRFStatusRFModeCapsEntry": cRFStatusRFModeCapsEntry,
       "cRFStatusRFModeCapsMode": cRFStatusRFModeCapsMode,
       "cRFStatusRFModeCapsModeDescr": cRFStatusRFModeCapsModeDescr,
       "cRFStatusIssuState": cRFStatusIssuState,
       "cRFStatusIssuStateRev1": cRFStatusIssuStateRev1,
       "cRFStatusIssuFromVersion": cRFStatusIssuFromVersion,
       "cRFStatusIssuToVersion": cRFStatusIssuToVersion,
       "cRFCfg": cRFCfg,
       "cRFCfgSplitMode": cRFCfgSplitMode,
       "cRFCfgKeepaliveThresh": cRFCfgKeepaliveThresh,
       "cRFCfgKeepaliveThreshMin": cRFCfgKeepaliveThreshMin,
       "cRFCfgKeepaliveThreshMax": cRFCfgKeepaliveThreshMax,
       "cRFCfgKeepaliveTimer": cRFCfgKeepaliveTimer,
       "cRFCfgKeepaliveTimerMin": cRFCfgKeepaliveTimerMin,
       "cRFCfgKeepaliveTimerMax": cRFCfgKeepaliveTimerMax,
       "cRFCfgNotifTimer": cRFCfgNotifTimer,
       "cRFCfgNotifTimerMin": cRFCfgNotifTimerMin,
       "cRFCfgNotifTimerMax": cRFCfgNotifTimerMax,
       "cRFCfgAdminAction": cRFCfgAdminAction,
       "cRFCfgNotifsEnabled": cRFCfgNotifsEnabled,
       "cRFCfgMaintenanceMode": cRFCfgMaintenanceMode,
       "cRFCfgRedundancyMode": cRFCfgRedundancyMode,
       "cRFCfgRedundancyModeDescr": cRFCfgRedundancyModeDescr,
       "cRFCfgRedundancyOperMode": cRFCfgRedundancyOperMode,
       "cRFHistory": cRFHistory,
       "cRFHistoryTableMaxLength": cRFHistoryTableMaxLength,
       "cRFHistorySwitchOverTable": cRFHistorySwitchOverTable,
       "cRFHistorySwitchOverEntry": cRFHistorySwitchOverEntry,
       "cRFHistorySwitchOverIndex": cRFHistorySwitchOverIndex,
       "cRFHistoryPrevActiveUnitId": cRFHistoryPrevActiveUnitId,
       "cRFHistoryCurrActiveUnitId": cRFHistoryCurrActiveUnitId,
       "cRFHistorySwitchOverReason": cRFHistorySwitchOverReason,
       "cRFHistorySwactTime": cRFHistorySwactTime,
       "cRFHistoryColdStarts": cRFHistoryColdStarts,
       "cRFHistoryStandByAvailTime": cRFHistoryStandByAvailTime,
       "cRFClient": cRFClient,
       "cRFStatusRFClientTable": cRFStatusRFClientTable,
       "cRFStatusRFClientEntry": cRFStatusRFClientEntry,
       "cRFStatusRFClientID": cRFStatusRFClientID,
       "cRFStatusRFClientDescr": cRFStatusRFClientDescr,
       "cRFStatusRFClientSeq": cRFStatusRFClientSeq,
       "cRFStatusRFClientRedTime": cRFStatusRFClientRedTime,
       "cRFStatusRFClientStatus": cRFStatusRFClientStatus,
       "ciscoRFMIBNotificationsPrefix": ciscoRFMIBNotificationsPrefix,
       "ciscoRFMIBNotifications": ciscoRFMIBNotifications,
       "ciscoRFSwactNotif": ciscoRFSwactNotif,
       "ciscoRFProgressionNotif": ciscoRFProgressionNotif,
       "ciscoRFIssuStateNotif": ciscoRFIssuStateNotif,
       "ciscoRFIssuStateNotifRev1": ciscoRFIssuStateNotifRev1,
       "ciscoRFMIBConformance": ciscoRFMIBConformance,
       "ciscoRFMIBCompliances": ciscoRFMIBCompliances,
       "ciscoRFMIBCompliance": ciscoRFMIBCompliance,
       "ciscoRFMIBComplianceRev1": ciscoRFMIBComplianceRev1,
       "ciscoRFMIBComplianceRev2": ciscoRFMIBComplianceRev2,
       "ciscoRFMIBComplianceRev3": ciscoRFMIBComplianceRev3,
       "ciscoRFMIBComplianceRev4": ciscoRFMIBComplianceRev4,
       "ciscoRFMIBComplianceRev5": ciscoRFMIBComplianceRev5,
       "ciscoRFMIBGroups": ciscoRFMIBGroups,
       "ciscoRFStatusGroup": ciscoRFStatusGroup,
       "ciscoRFConfigGroup": ciscoRFConfigGroup,
       "ciscoRFNotifGroup": ciscoRFNotifGroup,
       "ciscoRFConfigGroupRev1": ciscoRFConfigGroupRev1,
       "ciscoRFStatusGroupRev1": ciscoRFStatusGroupRev1,
       "ciscoRFHistoryGroup": ciscoRFHistoryGroup,
       "ciscoRFConfigRFOperModeGroup": ciscoRFConfigRFOperModeGroup,
       "ciscoRFStatusRFModeCapsGroup": ciscoRFStatusRFModeCapsGroup,
       "ciscoRFIssuStateNotifGroup": ciscoRFIssuStateNotifGroup,
       "ciscoRFIssuStateNotifGroupRev1": ciscoRFIssuStateNotifGroupRev1,
       "ciscoRFIssuStateObjGroup": ciscoRFIssuStateObjGroup,
       "ciscoRFIssuStateObjGroupRev1": ciscoRFIssuStateObjGroupRev1,
       "ciscoRFStatusClientGroup": ciscoRFStatusClientGroup}
)
