# SNMP MIB module (CISCO-WAN-MG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-MG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:45 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoWanMgMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10)
)
if mibBuilder.loadTexts:
    ciscoWanMgMIB.setRevisions(
        ("2005-05-27 00:00",
         "2004-01-20 00:00",
         "2002-06-14 00:00",
         "2001-05-25 00:00",
         "2000-07-19 15:00",
         "2000-03-27 00:00",
         "1999-11-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanMgMIB.setLastUpdated("200505270000Z")
if mibBuilder.loadTexts:
    ciscoWanMgMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanMgMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanMgMIB.setDescription("The MIB module for managing Media Gateways (MGs). Terms used: MG: Media Gateway MGC: Media Gateway Controller MGCP: Media Gateway Control Protocol NE: Notified Entity RSIP: Restart In Progress (MGCP standard message)")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanMgMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanMgMIBObjects = _CiscoWanMgMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1)
)
_MediaGateway_ObjectIdentity = ObjectIdentity
mediaGateway = _MediaGateway_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1)
)


class _MgName_Type(SnmpAdminString):
    """Custom type mgName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_MgName_Type.__name__ = "SnmpAdminString"
_MgName_Object = MibScalar
mgName = _MgName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 1),
    _MgName_Type()
)
mgName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mgName.setStatus("current")
if mibBuilder.loadTexts:
    mgName.setDescription("Denotes name of the MG, as it is identified by media gateway controllers. This corresponds to a domain name under which the Media Gateway could also be registered in a DNS.")


class _MgAdministrativeState_Type(Integer32):
    """Custom type mgAdministrativeState based on Integer32"""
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
        *(("inService", 1),
          ("commandedOutOfService", 2),
          ("pendingOutOfService", 3))
    )


_MgAdministrativeState_Type.__name__ = "Integer32"
_MgAdministrativeState_Object = MibScalar
mgAdministrativeState = _MgAdministrativeState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 2),
    _MgAdministrativeState_Type()
)
mgAdministrativeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgAdministrativeState.setStatus("current")
if mibBuilder.loadTexts:
    mgAdministrativeState.setDescription("This object indicates the current admin state of the Media Gateway. The possible admin states are: 'inService' - The MG is ready to provide service. In this state, the MG will respond to connection control requests, emit autonomous messages to MGCs as applicable, etc. 'commandedOutOfService' - The MG does not provide service and all resources have been released. In this state, the MG will not respond to any connection control requests or emit autonomous messages. 'pendingOutOfService' - This is a transitional state prior to going 'commandedOutOfService'. In this state the MG provides service but does not accept new service requests (i.e. creation of connections) will transition to 'commandedOutOfService' according to 'mgShutdownGraceTime'.")


class _MgAdministrativeStateControl_Type(Integer32):
    """Custom type mgAdministrativeStateControl based on Integer32"""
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
        *(("inService", 1),
          ("forcefulOutOfService", 2),
          ("gracefulOutOfService", 3))
    )


_MgAdministrativeStateControl_Type.__name__ = "Integer32"
_MgAdministrativeStateControl_Object = MibScalar
mgAdministrativeStateControl = _MgAdministrativeStateControl_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 3),
    _MgAdministrativeStateControl_Type()
)
mgAdministrativeStateControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mgAdministrativeStateControl.setStatus("current")
if mibBuilder.loadTexts:
    mgAdministrativeStateControl.setDescription("This control object is used to change the service state of the MG from 'inService' to 'commandedOutOfService' and from 'commandedOutOfService' to 'inService'. The resulting service state of the gateway is represented by 'mgAdministrativeState'. If set, this object triggers the following: 'inService': Transition 'mgAdministrativeState' to 'inService'. In the course, the MG's MGCs may get notified of this transition, e.g. in the case of MGCP through emission of RSIPs to registered call agents according to policy. 'forcefulOutOfService': Take the gateway out-of-service forcefully. This releases any resources at the MG. In the course, the MGCs may get notified of this transition, e.g. in the case of MGCP through emission of RSIPs to registered call agents according to policy. 'gracefulOutOfService': Take the gateway out-of-service gracefully. If there are no resources existing, 'mgAdministrative' transitions to 'commandedOutOfService' immediately. If resources exist, 'mgAdministrativeState' transitions to 'pendingOutOfService' thus initiating a graceful shutdown. In the course, the MGs MGCs may get notified of this transition, e.g. in the case of MGCP through emission of RSIPs to registered call agents according to policy.")


class _MgShutdownGraceTime_Type(Integer32):
    """Custom type mgShutdownGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_MgShutdownGraceTime_Type.__name__ = "Integer32"
_MgShutdownGraceTime_Object = MibScalar
mgShutdownGraceTime = _MgShutdownGraceTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 4),
    _MgShutdownGraceTime_Type()
)
mgShutdownGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mgShutdownGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    mgShutdownGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    mgShutdownGraceTime.setDescription("This object indicates the time in seconds after which an MG will transition from 'gracefulOutOfService' to 'forcefulOutOfService'. A value of -1 indicates that the MG allows for draining, i.e. will automatically transition after the last resource in use has been released. Otherwise, it essentially indicates the amount of time an MGC has to perform any cleanup, e.g. deletion of connections etc.")
_MgSupportedProtocolTable_Object = MibTable
mgSupportedProtocolTable = _MgSupportedProtocolTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 7)
)
if mibBuilder.loadTexts:
    mgSupportedProtocolTable.setStatus("current")
if mibBuilder.loadTexts:
    mgSupportedProtocolTable.setDescription("This is a table which identifies the protocols, along with their revisions that the media gateway supports for purposes of communication with an MGC. The table is created by the agent at system startup and cannot changed.")
_MgSupportedProtocolEntry_Object = MibTableRow
mgSupportedProtocolEntry = _MgSupportedProtocolEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 7, 1)
)
mgSupportedProtocolEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "mgProtocolNumber"),
)
if mibBuilder.loadTexts:
    mgSupportedProtocolEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgSupportedProtocolEntry.setDescription("Represents an individual table entry in mgSupportedProtocolTable.")


class _MgProtocolNumber_Type(Integer32):
    """Custom type mgProtocolNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgProtocolNumber_Type.__name__ = "Integer32"
_MgProtocolNumber_Object = MibTableColumn
mgProtocolNumber = _MgProtocolNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 7, 1, 1),
    _MgProtocolNumber_Type()
)
mgProtocolNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mgProtocolNumber.setStatus("current")
if mibBuilder.loadTexts:
    mgProtocolNumber.setDescription("Serves as index to this table.")


class _MgProtocolName_Type(SnmpAdminString):
    """Custom type mgProtocolName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_MgProtocolName_Type.__name__ = "SnmpAdminString"
_MgProtocolName_Object = MibTableColumn
mgProtocolName = _MgProtocolName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 1, 7, 1, 2),
    _MgProtocolName_Type()
)
mgProtocolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgProtocolName.setStatus("current")
if mibBuilder.loadTexts:
    mgProtocolName.setDescription("A control protocol and its revision supported by the call gateway. For example: 'MGCP 0.1 11/9/99' The protocol can be one of the control protocols like MGCP or it can be a signaling backhaul protocol or it can be resource co-ordination protocol like SRCP.")
_MediaGatewayController_ObjectIdentity = ObjectIdentity
mediaGatewayController = _MediaGatewayController_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2)
)
_MgcTable_Object = MibTable
mgcTable = _MgcTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1)
)
if mibBuilder.loadTexts:
    mgcTable.setStatus("current")
if mibBuilder.loadTexts:
    mgcTable.setDescription("This is a table which contains information about the individual MGCs.")
_MgcEntry_Object = MibTableRow
mgcEntry = _MgcEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1)
)
mgcEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "mgcNumber"),
)
if mibBuilder.loadTexts:
    mgcEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgcEntry.setDescription("Represents an individual table entry in mgcTable.")


class _MgcNumber_Type(Integer32):
    """Custom type mgcNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgcNumber_Type.__name__ = "Integer32"
_MgcNumber_Object = MibTableColumn
mgcNumber = _MgcNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 1),
    _MgcNumber_Type()
)
mgcNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mgcNumber.setStatus("current")
if mibBuilder.loadTexts:
    mgcNumber.setDescription("Serves as index to this table.")


class _MgcName_Type(SnmpAdminString):
    """Custom type mgcName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_MgcName_Type.__name__ = "SnmpAdminString"
_MgcName_Object = MibTableColumn
mgcName = _MgcName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 2),
    _MgcName_Type()
)
mgcName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcName.setStatus("current")
if mibBuilder.loadTexts:
    mgcName.setDescription("Denotes the name of the media gateway controller. This corresponds to a domain name under which the MGC could also be registered in a DNS. Once the row has become active, this value may not be modified.")


class _MgcDnsResolution_Type(TruthValue):
    """Custom type mgcDnsResolution based on TruthValue"""
    defaultValue = 2


_MgcDnsResolution_Type.__name__ = "TruthValue"
_MgcDnsResolution_Object = MibTableColumn
mgcDnsResolution = _MgcDnsResolution_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 3),
    _MgcDnsResolution_Type()
)
mgcDnsResolution.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgcDnsResolution.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcDnsResolution.setDescription("Indicates how the MG resolves the IP address of the MGC. 'true(1)' - the resolution is done using an external DNS server. 'false(2)' - the resolution is done using mgcResolutionTable.")


class _MgcAssociationState_Type(Integer32):
    """Custom type mgcAssociationState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("mgcUnassociated", 1),
          ("mgcAssociated", 2),
          ("mgcAssociatedCommLoss", 3))
    )


_MgcAssociationState_Type.__name__ = "Integer32"
_MgcAssociationState_Object = MibTableColumn
mgcAssociationState = _MgcAssociationState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 4),
    _MgcAssociationState_Type()
)
mgcAssociationState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgcAssociationState.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcAssociationState.setDescription("Represents the state of the association between the MG and the MGC. The possible values are: 'mgcUnassociated' : MG and MGC are not associated. For example, in the case where MGCP is the coordination protocol, it means no subscription to autonomous messages such as RSIP but control requests would be answered. 'mgcAssociated' : MG and MGC are associated. E.g. in the case where MGC is the coordination protocol, it means MGC is subscribed to autonomous messages such as RSIP. 'mgcAssociatedCommLoss' : Associated but MGC unreachable. This object is being moved to the mgcRedundancyGrpParamTable. This object is deprecated because the association state is defined per MGC redundancy group, rather than per MGC.")


class _MgcAssociationStateControl_Type(Integer32):
    """Custom type mgcAssociationStateControl based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("mgcUnassociate", 1),
          ("mgcAssociate", 2),
          ("mgcClear", 3))
    )


_MgcAssociationStateControl_Type.__name__ = "Integer32"
_MgcAssociationStateControl_Object = MibTableColumn
mgcAssociationStateControl = _MgcAssociationStateControl_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 5),
    _MgcAssociationStateControl_Type()
)
mgcAssociationStateControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcAssociationStateControl.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcAssociationStateControl.setDescription("Used to control the association state, as represented by mgcAssociationState. The possible value for a set operation on this object are: 'mgcUnassociate': Transition from any state to 'mgcUnassociated'. If registered, MG will initiate deregistration. 'mgcAssociate' : Transition to 'mgcAssociated'. If applicable, MG will register with MGC. If MGCP is the coordination protocol, MG will send RSIP. If MG cannot establish communication, it will subsequently transition into 'mgcAssociatedCommLoss' for the 'mgcAssociationState' object. If MG is already associated with MGC, no transition will take place and mgcAssociationState shall not change. 'mgcClear' : No action will be taken. This means that the Media Gateway will not initiate any association/unassociation. This object is being moved to the mgcRedundancyGrpParamTable. This object is deprecated because the association state control is defined per MGC redundancy group, rather than per MGC.")


class _MgcUnassociationPolicy_Type(Integer32):
    """Custom type mgcUnassociationPolicy based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("mgcNoAction", 1),
          ("mgcRelease", 2))
    )


_MgcUnassociationPolicy_Type.__name__ = "Integer32"
_MgcUnassociationPolicy_Object = MibTableColumn
mgcUnassociationPolicy = _MgcUnassociationPolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 6),
    _MgcUnassociationPolicy_Type()
)
mgcUnassociationPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcUnassociationPolicy.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcUnassociationPolicy.setDescription("Indicates what MG will do when mgcAssociationState transitions to unassociated. 'mgcNoAction' : indicates that MG will take no further action. In particular, no resources will be released nor connections be flushed. 'mgcRelease' : indicates that upon unassociation, the MG will release all resources and flush all connections. This object may not always be configurable, i.e. be read only in some agent implementations. In these cases, mgcNoAction shall be supported as the default value.")


class _MgcCommLossUnassociationTimeout_Type(Integer32):
    """Custom type mgcCommLossUnassociationTimeout based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_MgcCommLossUnassociationTimeout_Type.__name__ = "Integer32"
_MgcCommLossUnassociationTimeout_Object = MibTableColumn
mgcCommLossUnassociationTimeout = _MgcCommLossUnassociationTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 7),
    _MgcCommLossUnassociationTimeout_Type()
)
mgcCommLossUnassociationTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcCommLossUnassociationTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcCommLossUnassociationTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    mgcCommLossUnassociationTimeout.setDescription("Indicates how long, in seconds, upon detection of a communication loss, subscriptions to autonomous notifications (such as notification requests and RSIPs in the case of MGCP) remain valid and communications will be reattempted for an MGC in 'mgcAssociatedCommLoss' state. A value of -1 indicates that the MGC may remain in 'mgcAssociatedCommLoss' state indefinitely. A value of 0 indicates that the MGC transitions into 'mgcUnassociated' state immediately. This object may not always be configurable, i.e. be read only in some agent implementations. An MG implementation may not support differentiation of the timeout between associations. In such an event, any modification to the value for one MGC will take effect globally.")
_MgcRowStatus_Type = RowStatus
_MgcRowStatus_Object = MibTableColumn
mgcRowStatus = _MgcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 1, 1, 8),
    _MgcRowStatus_Type()
)
mgcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mgcRowStatus.setDescription("Controls the creation and deletion of a table entry. An entry may be created using the 'createAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent. An entry may be deleted by setting the RowStatus to 'destroy'. Other options such as `createAndWait', 'notInService', 'notReady' will not be used. For creating the row, a value for mgcName must be provided. This mgcName should be already added in mgDomainName table and at least 1 IP should associated to this mgcName. To all other objects, defaults defined by the agent implementation may apply. Deletion of a row with mgcAssociationState other than unassociated shall be rejected.")
_MgcProtocolTable_Object = MibTable
mgcProtocolTable = _MgcProtocolTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 2)
)
if mibBuilder.loadTexts:
    mgcProtocolTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcProtocolTable.setDescription("This table contains information about which protocols are being used in a particular association between the gateway and the MGCs. Because there may be a number of different protocols in use for a particular control association between the gateway and an MGC, this information is kept in a separate table rather than being included in mgcTable. In effect, it constitutes a relationship between mgcTable and mgSupportedProtocolTable. With support for multiple MGC redundancy groups, the protocols will be defined per MGC redundancy group rather than per MGC. A new table mgcRedundancyGrpProtocolTable is introduced.")
_MgcProtocolEntry_Object = MibTableRow
mgcProtocolEntry = _MgcProtocolEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 2, 1)
)
mgcProtocolEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "mgcNumber"),
    (0, "CISCO-WAN-MG-MIB", "mgProtocolNumber"),
)
if mibBuilder.loadTexts:
    mgcProtocolEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcProtocolEntry.setDescription("Represents an individual table entry in mgcProtocolTable. mgcNumber references the media gateway controller, constituting a foreign key into mgcTable and adapting the value of mgcNumber of that MGC. mgProtocolNumber references the protocol, reflecting the mgProtocolNumber from the mgSupportedProtocolTable. When active, it is expected that mgcNumber and mgcProtocolNumber contain valid values that maintain referential integrity, i.e. constitute valid foreign keys into mgcTable and mgSupportedProtocolTable respectively. The attempt to create a row that would violate referential integrity shall be rejected. With support for multiple MGC redundancy groups, the protocols will be defined per MGC redundancy group rather than per MGC.")
_MgcProtocolRowStatus_Type = RowStatus
_MgcProtocolRowStatus_Object = MibTableColumn
mgcProtocolRowStatus = _MgcProtocolRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 2, 1, 1),
    _MgcProtocolRowStatus_Type()
)
mgcProtocolRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcProtocolRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    mgcProtocolRowStatus.setDescription("Controls the creation and deletion of a table entry. An entry may be created using the 'createAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent. An entry may be deleted by setting the RowStatus to 'destroy'. Other options such as `createAndWait', 'notInService', 'notReady' will not be used. With support for multiple MGC redundancy groups, the protocols will be defined per MGC redundancy group rather than per MGC.")


class _MaxConcurrentMgcs_Type(Unsigned32):
    """Custom type maxConcurrentMgcs based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MaxConcurrentMgcs_Type.__name__ = "Unsigned32"
_MaxConcurrentMgcs_Object = MibScalar
maxConcurrentMgcs = _MaxConcurrentMgcs_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 2, 3),
    _MaxConcurrentMgcs_Type()
)
maxConcurrentMgcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    maxConcurrentMgcs.setStatus("current")
if mibBuilder.loadTexts:
    maxConcurrentMgcs.setUnits("controllers")
if mibBuilder.loadTexts:
    maxConcurrentMgcs.setDescription("This object identifies the maximum number of MGCs the MG can have.")
_MediaGatewayEndpoint_ObjectIdentity = ObjectIdentity
mediaGatewayEndpoint = _MediaGatewayEndpoint_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3)
)
_MgEndpointTable_Object = MibTable
mgEndpointTable = _MgEndpointTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1)
)
if mibBuilder.loadTexts:
    mgEndpointTable.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointTable.setDescription("This table contains information about the individual endpoints.")
_MgEndpointEntry_Object = MibTableRow
mgEndpointEntry = _MgEndpointEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1)
)
mgEndpointEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "mgEndpointNumber"),
)
if mibBuilder.loadTexts:
    mgEndpointEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointEntry.setDescription("Represents an individual table entry in mgEndpointTable.")


class _MgEndpointNumber_Type(Integer32):
    """Custom type mgEndpointNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgEndpointNumber_Type.__name__ = "Integer32"
_MgEndpointNumber_Object = MibTableColumn
mgEndpointNumber = _MgEndpointNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 1),
    _MgEndpointNumber_Type()
)
mgEndpointNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mgEndpointNumber.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointNumber.setDescription("Identifies endpoint as it is known by the NE. The endpoint number is unique for the entire MG and ranges from 1 to the maximum number of endpoints that the MG can support.")


class _MgEndpointLineNumber_Type(Integer32):
    """Custom type mgEndpointLineNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgEndpointLineNumber_Type.__name__ = "Integer32"
_MgEndpointLineNumber_Object = MibTableColumn
mgEndpointLineNumber = _MgEndpointLineNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 2),
    _MgEndpointLineNumber_Type()
)
mgEndpointLineNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgEndpointLineNumber.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointLineNumber.setDescription("Identifies the DS1 line. Generally, this will correspond to the ifIndex of the physical interface terminating the line. Once the row has become active, this value may not be changed.")
_MgEndpointName_Type = SnmpAdminString
_MgEndpointName_Object = MibTableColumn
mgEndpointName = _MgEndpointName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 3),
    _MgEndpointName_Type()
)
mgEndpointName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgEndpointName.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointName.setDescription("Identifies endpoint as it is known by the MGC. If MG and MGC use a mutually agreed upon convention, this may be supplied by the agent, i.e. be read-only.")


class _MgEndpointSpeed_Type(Unsigned32):
    """Custom type mgEndpointSpeed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MgEndpointSpeed_Type.__name__ = "Unsigned32"
_MgEndpointSpeed_Object = MibTableColumn
mgEndpointSpeed = _MgEndpointSpeed_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 4),
    _MgEndpointSpeed_Type()
)
mgEndpointSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgEndpointSpeed.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointSpeed.setUnits("Kbps")
if mibBuilder.loadTexts:
    mgEndpointSpeed.setDescription("Indicates the endpoint's bandwidth, in Kbps. Typically, this will be 64 times the number of channels terminated by the endpoint.")


class _MgEndpointState_Type(Integer32):
    """Custom type mgEndpointState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("mgEndpointActive", 1),
          ("mgEndpointFailed", 2),
          ("mgEndpointDegraded", 3))
    )


_MgEndpointState_Type.__name__ = "Integer32"
_MgEndpointState_Object = MibTableColumn
mgEndpointState = _MgEndpointState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 5),
    _MgEndpointState_Type()
)
mgEndpointState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgEndpointState.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointState.setDescription("Indicates the state of the endpoint. 'mgEndpointActive' - the endpoint is in service and operational. 'mgEndpointFailed' - the endpoint is in service but not operational, e.g. because a line that the endpoint belongs to is in a state of service affecting alarm. 'mgEndpointDegraded' - the endpoint is in service but not fully operational, e.g. in cases with endpoints with channels on multiple lines, when one of the lines is in a state of service affecting alarm If MGCP is used as the control protocol, the following transitions will generally trigger an RSIP command: from 'mgEndpointActive'/'mgEndpointDegraded' to 'mgEndpointFailed' or from 'mgEndpointFailed' to 'mgEndpointDegraded'/'mgEndpointActive'. Transitions between 'mgEndpointActive' and 'mgEndpointDegraded' will generally not trigger emission of RSIP.")


class _MgEndpointChannelMap_Type(Integer32):
    """Custom type mgEndpointChannelMap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MgEndpointChannelMap_Type.__name__ = "Integer32"
_MgEndpointChannelMap_Object = MibTableColumn
mgEndpointChannelMap = _MgEndpointChannelMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 6),
    _MgEndpointChannelMap_Type()
)
mgEndpointChannelMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgEndpointChannelMap.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointChannelMap.setDescription("Bit map of DS0s used by the endpoint. Bit positions set to '1' represent DS0s used by the endpoint. The Bit position corresponds to the DS0 number. Once the row has become active, this value may not be changed.")
_MgEndpointRowStatus_Type = RowStatus
_MgEndpointRowStatus_Object = MibTableColumn
mgEndpointRowStatus = _MgEndpointRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 1, 1, 7),
    _MgEndpointRowStatus_Type()
)
mgEndpointRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgEndpointRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointRowStatus.setDescription("Controls the creation and deletion of a table entry. An entry may be created using the 'createAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent thereby creating an endpoint. An endpoint may be deleted by setting the RowStatus to 'destroy'. Other options such as `createAndWait', 'notInService', 'notReady' will not be used. On creation, values for mgEndpointLineNumber and mgEndpointChannelMap have to be supplied.")


class _MgEndpointCreationPolicy_Type(Integer32):
    """Custom type mgEndpointCreationPolicy based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("dynamic", 1),
          ("strictDynamic", 2),
          ("static", 3))
    )


_MgEndpointCreationPolicy_Type.__name__ = "Integer32"
_MgEndpointCreationPolicy_Object = MibScalar
mgEndpointCreationPolicy = _MgEndpointCreationPolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 2),
    _MgEndpointCreationPolicy_Type()
)
mgEndpointCreationPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mgEndpointCreationPolicy.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointCreationPolicy.setDescription("Identifies whether the MG creates endpoints for connections involving single channels (e.g. DS0s) dynamically upon receipt of a create connection request in the control protocol, or whether the endpoints have to be configured statically. This does not apply for endpoints involving several channels (such as nx64) which will in general be configured statically. 'dynamic': Endpoint created dynamically if not already existing. 'strictDynamic': Endpoint created dynamically; connection requests must not refer to preexisting endpoint. 'static': Endpoint statically provisioned. This object will in general not be configurable, i.e. be read only in most agent implementations.")
_MgEndpointExtTable_Object = MibTable
mgEndpointExtTable = _MgEndpointExtTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 3)
)
if mibBuilder.loadTexts:
    mgEndpointExtTable.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointExtTable.setDescription("This table extends the mgEndpointTable. Objects that do not directly describe the endpoint but extend the rules to configure the mgEndpointTable can be added to this table. Each table entry describes an instance of an endpoint on a media gateway.")
_MgEndpointExtEntry_Object = MibTableRow
mgEndpointExtEntry = _MgEndpointExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    mgEndpointExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointExtEntry.setDescription("Each entry represents a media gateway endpoint interface.")


class _MgEndpointRepetition_Type(Unsigned32):
    """Custom type mgEndpointRepetition based on Unsigned32"""
    defaultValue = 1


_MgEndpointRepetition_Type.__name__ = "Unsigned32"
_MgEndpointRepetition_Object = MibTableColumn
mgEndpointRepetition = _MgEndpointRepetition_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 3, 3, 1, 1),
    _MgEndpointRepetition_Type()
)
mgEndpointRepetition.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgEndpointRepetition.setStatus("current")
if mibBuilder.loadTexts:
    mgEndpointRepetition.setDescription("This object is used to create multiple rows in the mgEndpointTable as specified in the SNMP PDU, starting from the row specified by the index of the instance for the number of rows specified in this object. The repetition operation will start from the mgEndpointNumber, mgEndpointLineNumber and mgEndpointChannelMap that is specified in the PDU and will add rows for the number specified in this object. If for a given mgEndpointLineNumber all the endpoints channels are exhausted, it will proceed to the next mgEndpointLineNumber. This will continue until the number of repetitions specified in this object is exhausted or the number of DS1s and endpoints is exhausted, whichever comes first. The agent will need to be able to populate the objects in the mgEndpointTable with the appropriate values as new rows are created. ")
_MediaGatewayLine_ObjectIdentity = ObjectIdentity
mediaGatewayLine = _MediaGatewayLine_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 4)
)
_LineAssignmentTable_Object = MibTable
lineAssignmentTable = _LineAssignmentTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 4, 1)
)
if mibBuilder.loadTexts:
    lineAssignmentTable.setStatus("current")
if mibBuilder.loadTexts:
    lineAssignmentTable.setDescription("This table contains information about each line in the media gateway.")
_LineAssignmentEntry_Object = MibTableRow
lineAssignmentEntry = _LineAssignmentEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 4, 1, 1)
)
lineAssignmentEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "lineNumber"),
)
if mibBuilder.loadTexts:
    lineAssignmentEntry.setStatus("current")
if mibBuilder.loadTexts:
    lineAssignmentEntry.setDescription("Represents an individual table entry in lineAssignmentTable.")


class _LineNumber_Type(Integer32):
    """Custom type lineNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_LineNumber_Type.__name__ = "Integer32"
_LineNumber_Object = MibTableColumn
lineNumber = _LineNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 4, 1, 1, 1),
    _LineNumber_Type()
)
lineNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lineNumber.setStatus("current")
if mibBuilder.loadTexts:
    lineNumber.setDescription("Identifies the DS1 line. Generally, this will correspond to the ifIndex of the physical interface terminating the line.")


class _ChannelAssignment_Type(Integer32):
    """Custom type channelAssignment based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_ChannelAssignment_Type.__name__ = "Integer32"
_ChannelAssignment_Object = MibTableColumn
channelAssignment = _ChannelAssignment_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 4, 1, 1, 2),
    _ChannelAssignment_Type()
)
channelAssignment.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    channelAssignment.setStatus("current")
if mibBuilder.loadTexts:
    channelAssignment.setDescription("Each bit that is set represents that the corresponding DS0 is in use, either because it has been assigned to an endpoint or because it constitutes a signaling channel that is not available for assignment to an endpoint.")


class _LineName_Type(SnmpAdminString):
    """Custom type lineName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_LineName_Type.__name__ = "SnmpAdminString"
_LineName_Object = MibTableColumn
lineName = _LineName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 4, 1, 1, 3),
    _LineName_Type()
)
lineName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineName.setStatus("current")
if mibBuilder.loadTexts:
    lineName.setDescription("Line name as identified by the MGC, if applicable. The default line name is 'LINE'. If MG uses a common convention, this may be supplied by the agent, i.e. be read-only.")
_MediaGatewayControllerResolution_ObjectIdentity = ObjectIdentity
mediaGatewayControllerResolution = _MediaGatewayControllerResolution_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5)
)
_MgcResolutionTable_Object = MibTable
mgcResolutionTable = _MgcResolutionTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1)
)
if mibBuilder.loadTexts:
    mgcResolutionTable.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionTable.setDescription("This table provides the name to IP address mapping for each of the MGCs, external DNS server, tftp server and announcement server. It also stores the IP addresses of external resolved domain name. Several addresses may be associated with a single name.")
_MgcResolutionEntry_Object = MibTableRow
mgcResolutionEntry = _MgcResolutionEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1)
)
mgcResolutionEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "mgcResolutionIndex"),
)
if mibBuilder.loadTexts:
    mgcResolutionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionEntry.setDescription("Represents an individual table entry in mgcResolutionTable.")


class _MgcResolutionIndex_Type(Integer32):
    """Custom type mgcResolutionIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgcResolutionIndex_Type.__name__ = "Integer32"
_MgcResolutionIndex_Object = MibTableColumn
mgcResolutionIndex = _MgcResolutionIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 1),
    _MgcResolutionIndex_Type()
)
mgcResolutionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mgcResolutionIndex.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionIndex.setDescription("Serves as index to this table. The table will be divided into two, index 1 to 88 will be used by the user and index 89 to 176 will be used by the VDNS to fill in the externally resolved IP address.")


class _MgcResolutionName_Type(SnmpAdminString):
    """Custom type mgcResolutionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_MgcResolutionName_Type.__name__ = "SnmpAdminString"
_MgcResolutionName_Object = MibTableColumn
mgcResolutionName = _MgcResolutionName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 2),
    _MgcResolutionName_Type()
)
mgcResolutionName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcResolutionName.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionName.setDescription("Denotes the name of the entity (MGC and/or NE) whose address is to be resolved. Once the row has become active, this value may not be changed.")
_MgcResolutionIpAddress_Type = IpAddress
_MgcResolutionIpAddress_Object = MibTableColumn
mgcResolutionIpAddress = _MgcResolutionIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 3),
    _MgcResolutionIpAddress_Type()
)
mgcResolutionIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcResolutionIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionIpAddress.setDescription("Denotes the IP address of the entity. Once the row has become active, this value may not be changed. To change the IP address, an entry will have to be removed and a new entry will have to be added.")


class _MgcResolutionCommState_Type(Integer32):
    """Custom type mgcResolutionCommState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("csActive", 1),
          ("csInactive", 2))
    )


_MgcResolutionCommState_Type.__name__ = "Integer32"
_MgcResolutionCommState_Object = MibTableColumn
mgcResolutionCommState = _MgcResolutionCommState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 4),
    _MgcResolutionCommState_Type()
)
mgcResolutionCommState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgcResolutionCommState.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionCommState.setDescription("Indicates whether the address is the one currently applied for communications with the system of that name. 'csActive' - name resolves to that IP address 'csInactive' - IP address currently not in use On creation of the row, this value will be 'csInactive', although it may transition immediately to active, triggering the notification of 'mgcCommStateActive' specified in CISCO-VISM-TRAPS-MIB.")


class _MgcResolutionPreference_Type(Integer32):
    """Custom type mgcResolutionPreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgcResolutionPreference_Type.__name__ = "Integer32"
_MgcResolutionPreference_Object = MibTableColumn
mgcResolutionPreference = _MgcResolutionPreference_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 5),
    _MgcResolutionPreference_Type()
)
mgcResolutionPreference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcResolutionPreference.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionPreference.setDescription("This object can be used by the MG in the selection of an IP address if multiple IP addresses are available for the same name. This object cannot be modified after this entry is created. It has to be unique among various IP addresses of a same domain name. In which case the IP address associated with mgcResolutionPreference 1 would be selected over the IP address associated with mgcResolutionPreference 2.")
_MgcResolutionRowStatus_Type = RowStatus
_MgcResolutionRowStatus_Object = MibTableColumn
mgcResolutionRowStatus = _MgcResolutionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 6),
    _MgcResolutionRowStatus_Type()
)
mgcResolutionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcResolutionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mgcResolutionRowStatus.setDescription("Controls the creation and deletion of a table entry. An entry may be created using the 'createAndGo' option. mgcResolutionIndex, mgcResolutionName, mgcResolutionIpAddress, and mgcResolutionPreference should be provided when creating an entry. mgcResolutionIndex can be 1 - 88. Entries with index 89 - 176 will be implicitly added when VDNS resolves IP addresses of domain servers. Usually maximum 8 IP addresses can be added to one mgcName. For external DNS server only 3 IP addresses with the highest will be used. Before creating an entry in this table one entry should already been created in mgDomainNameTable with the same name as mgcResolutionName. When the row is successfully created, the RowStatus would be set to 'active' by the agent. An entry may be deleted by setting the RowStatus to 'destroy'. Only mgcResolutionIndex should be provided to delete an entry. The last IP within 1 - 88 should not be deleted if the mgcResolutionName is still configured for MGC, tftp server, external DNS server, PRI backhaul session group or announcement server and there is no external resolved IP (entry 89 - 176) for this domain name. Other options such as `createAndWait', 'notInService', 'notReady' will not be used.")


class _MgcDnsResolutionFlag_Type(Integer32):
    """Custom type mgcDnsResolutionFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("external", 2))
    )


_MgcDnsResolutionFlag_Type.__name__ = "Integer32"
_MgcDnsResolutionFlag_Object = MibTableColumn
mgcDnsResolutionFlag = _MgcDnsResolutionFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 5, 1, 1, 7),
    _MgcDnsResolutionFlag_Type()
)
mgcDnsResolutionFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgcDnsResolutionFlag.setStatus("current")
if mibBuilder.loadTexts:
    mgcDnsResolutionFlag.setDescription("All entries statically configured by the customer (i.e. all entries in the top half of the table) will have the flag set to 'internal'. All IP addresses obtained due to external resolution of the domain name (that is, entries in the bottom half of the table) will have this flag set to 'external'.")
_MediaGatewayDomainName_ObjectIdentity = ObjectIdentity
mediaGatewayDomainName = _MediaGatewayDomainName_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6)
)
_MgDomainNameTable_Object = MibTable
mgDomainNameTable = _MgDomainNameTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6, 1)
)
if mibBuilder.loadTexts:
    mgDomainNameTable.setStatus("current")
if mibBuilder.loadTexts:
    mgDomainNameTable.setDescription("This table provides the domain names that are configured by users. The domain names could refer to Call Agents, tftp server for CAS file download, external DNS server or announcement server.")
_MgDomainNameEntry_Object = MibTableRow
mgDomainNameEntry = _MgDomainNameEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6, 1, 1)
)
mgDomainNameEntry.setIndexNames(
    (0, "CISCO-WAN-MG-MIB", "mgDomainNameIndex"),
)
if mibBuilder.loadTexts:
    mgDomainNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgDomainNameEntry.setDescription("Represents an individual table entry in mgDomainNameTable.")


class _MgDomainNameIndex_Type(Integer32):
    """Custom type mgDomainNameIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgDomainNameIndex_Type.__name__ = "Integer32"
_MgDomainNameIndex_Object = MibTableColumn
mgDomainNameIndex = _MgDomainNameIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6, 1, 1, 1),
    _MgDomainNameIndex_Type()
)
mgDomainNameIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mgDomainNameIndex.setStatus("current")
if mibBuilder.loadTexts:
    mgDomainNameIndex.setDescription("This object serves as index to this table.")


class _MgDomainName_Type(SnmpAdminString):
    """Custom type mgDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_MgDomainName_Type.__name__ = "SnmpAdminString"
_MgDomainName_Object = MibTableColumn
mgDomainName = _MgDomainName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6, 1, 1, 2),
    _MgDomainName_Type()
)
mgDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgDomainName.setStatus("current")
if mibBuilder.loadTexts:
    mgDomainName.setDescription("This object denotes the domain name of MGCs, tftp server, external DNS server or announcement server. Once the row has become active, this value may not be changed.")


class _MgDnsResolutionType_Type(Integer32):
    """Custom type mgDnsResolutionType based on Integer32"""
    defaultValue = 1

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
        *(("internalOnly", 1),
          ("externalOnly", 2),
          ("internalFirst", 3),
          ("externalFirst", 4))
    )


_MgDnsResolutionType_Type.__name__ = "Integer32"
_MgDnsResolutionType_Object = MibTableColumn
mgDnsResolutionType = _MgDnsResolutionType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6, 1, 1, 3),
    _MgDnsResolutionType_Type()
)
mgDnsResolutionType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgDnsResolutionType.setStatus("current")
if mibBuilder.loadTexts:
    mgDnsResolutionType.setDescription("This object determines the kind of DNS resolution to be applied for a particular domain name. 'internalOnly' means that the gateway will not try to resolve the IP address for this domain name using external DNS. The IP address/es for this domain name will be obtained from the first half of mgcResolutionTable, which are added by the user. 'externalOnly' means the IP address for this domain name will be resolved externally using external DNS. 'internalFirst' means the first preference will be given to statically provisioned IP address/es, followed the IP address/es resolved using external DNS. 'externalFirst' means the first preference will be given to IP addresses resolved using external DNS followed by statically provisioned IP addresses. This object can be modified when mgDomainNameRowStatus is active except that if the mgDomainName refers to external DNS server then this object cannot be changed. The request to change from 'internalOnly' to other types will be rejected if external DNS server is 'NULL'. The external DNS server can be set to 'NULL' through the object vismExtDnsServerDn in CISCO-VISM-MODULE-MIB. When user change this object to 'internalOnly' then all the externally resolved IP addresses should be implicitly deleted from mgcResolutionTable.")
_MgDomainNameRowStatus_Type = RowStatus
_MgDomainNameRowStatus_Object = MibTableColumn
mgDomainNameRowStatus = _MgDomainNameRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 1, 6, 1, 1, 4),
    _MgDomainNameRowStatus_Type()
)
mgDomainNameRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgDomainNameRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mgDomainNameRowStatus.setDescription("Controls the creation and deletion and of a table entry. An entry may be created using the 'createAndGo' option. User can only set mgDnsResolutionType to 'internalOnly'. The request to set an entry with mgDnsResolutionType of 'externalOnly', 'internalFirst' or 'externalFirst' would be rejected if the external DNS server is 'NULL'. When the row is successfully created, the RowStatus would be set to 'active' by the agent. An entry may be deleted by setting the RowStatus to 'destroy'. The deletion of an entry will be rejected if there is still reference to this domain name. For example, it cannot be deleted if it is configured as MGC, tftp server, external DNS server or announcement server. Also user added IPs should already been deleted. After delete the domain name externally resolved IPs are purged implicitly. The request to change from 'internalOnly' to other types will be rejected if external DNS server is 'NULL'. Other options such as `createAndWait', 'notInService', 'notReady' will not be used.")
_MgMIBConformance_ObjectIdentity = ObjectIdentity
mgMIBConformance = _MgMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3)
)
_MgMIBCompliances_ObjectIdentity = ObjectIdentity
mgMIBCompliances = _MgMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 1)
)
_MgMIBGroups_ObjectIdentity = ObjectIdentity
mgMIBGroups = _MgMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2)
)
mgEndpointEntry.registerAugmentions(
    ("CISCO-WAN-MG-MIB",
     "mgEndpointExtEntry")
)
mgEndpointExtEntry.setIndexNames(*mgEndpointEntry.getIndexNames())

# Managed Objects groups

mediaGatewayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 1)
)
mediaGatewayGroup.setObjects(
      *(("CISCO-WAN-MG-MIB", "mgName"),
        ("CISCO-WAN-MG-MIB", "mgAdministrativeState"),
        ("CISCO-WAN-MG-MIB", "mgAdministrativeStateControl"),
        ("CISCO-WAN-MG-MIB", "mgShutdownGraceTime"),
        ("CISCO-WAN-MG-MIB", "mgProtocolName"))
)
if mibBuilder.loadTexts:
    mediaGatewayGroup.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayGroup.setDescription("This group contains objects that apply to the media gateway as a whole, such as global parameters and state.")

mediaGatewayControllerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 2)
)
mediaGatewayControllerGroup.setObjects(
      *(("CISCO-WAN-MG-MIB", "maxConcurrentMgcs"),
        ("CISCO-WAN-MG-MIB", "mgcName"),
        ("CISCO-WAN-MG-MIB", "mgcDnsResolution"),
        ("CISCO-WAN-MG-MIB", "mgcAssociationState"),
        ("CISCO-WAN-MG-MIB", "mgcAssociationStateControl"),
        ("CISCO-WAN-MG-MIB", "mgcUnassociationPolicy"),
        ("CISCO-WAN-MG-MIB", "mgcCommLossUnassociationTimeout"),
        ("CISCO-WAN-MG-MIB", "mgcRowStatus"),
        ("CISCO-WAN-MG-MIB", "mgcProtocolRowStatus"))
)
if mibBuilder.loadTexts:
    mediaGatewayControllerGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    mediaGatewayControllerGroup.setDescription("This group contains objects that describe the Media Gateway Controllers with which the Media gateway communicates.")

mediaGatewayEndpointGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 3)
)
mediaGatewayEndpointGroup.setObjects(
      *(("CISCO-WAN-MG-MIB", "mgEndpointCreationPolicy"),
        ("CISCO-WAN-MG-MIB", "mgEndpointName"),
        ("CISCO-WAN-MG-MIB", "mgEndpointLineNumber"),
        ("CISCO-WAN-MG-MIB", "mgEndpointSpeed"),
        ("CISCO-WAN-MG-MIB", "mgEndpointState"),
        ("CISCO-WAN-MG-MIB", "mgEndpointChannelMap"),
        ("CISCO-WAN-MG-MIB", "mgEndpointRowStatus"))
)
if mibBuilder.loadTexts:
    mediaGatewayEndpointGroup.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayEndpointGroup.setDescription("This group contains objects describing the media gateway's endpoints.")

mediaGatewayLineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 4)
)
mediaGatewayLineGroup.setObjects(
      *(("CISCO-WAN-MG-MIB", "channelAssignment"),
        ("CISCO-WAN-MG-MIB", "lineName"))
)
if mibBuilder.loadTexts:
    mediaGatewayLineGroup.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayLineGroup.setDescription("This group contains objects which relate lines to endpoints. These objects complement the information contained in a line MIB.")

mediaGatewayControllerResolutionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 5)
)
mediaGatewayControllerResolutionGroup.setObjects(
      *(("CISCO-WAN-MG-MIB", "mgcResolutionName"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionIpAddress"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionCommState"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionPreference"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionRowStatus"))
)
if mibBuilder.loadTexts:
    mediaGatewayControllerResolutionGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    mediaGatewayControllerResolutionGroup.setDescription("This group contains information to resolve names to IP addresses in the absence of DNS support.")

mediaGatewayControllerGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 6)
)
mediaGatewayControllerGroup1.setObjects(
      *(("CISCO-WAN-MG-MIB", "maxConcurrentMgcs"),
        ("CISCO-WAN-MG-MIB", "mgcName"),
        ("CISCO-WAN-MG-MIB", "mgcAssociationState"),
        ("CISCO-WAN-MG-MIB", "mgcAssociationStateControl"),
        ("CISCO-WAN-MG-MIB", "mgcUnassociationPolicy"),
        ("CISCO-WAN-MG-MIB", "mgcCommLossUnassociationTimeout"),
        ("CISCO-WAN-MG-MIB", "mgcRowStatus"),
        ("CISCO-WAN-MG-MIB", "mgcProtocolRowStatus"))
)
if mibBuilder.loadTexts:
    mediaGatewayControllerGroup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    mediaGatewayControllerGroup1.setDescription("This group contains objects that describe the MGCs with which the MG communicates.")

mediaGatewayControllerResolutionGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 7)
)
mediaGatewayControllerResolutionGroup1.setObjects(
      *(("CISCO-WAN-MG-MIB", "mgcResolutionName"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionIpAddress"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionCommState"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionPreference"),
        ("CISCO-WAN-MG-MIB", "mgcResolutionRowStatus"),
        ("CISCO-WAN-MG-MIB", "mgcDnsResolutionFlag"))
)
if mibBuilder.loadTexts:
    mediaGatewayControllerResolutionGroup1.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayControllerResolutionGroup1.setDescription("This group contains information to resolve names to IP addresses both in the absence of DNS support and with DNS support.")

mediaGatewayDomainNameGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 8)
)
mediaGatewayDomainNameGroup.setObjects(
      *(("CISCO-WAN-MG-MIB", "mgDomainName"),
        ("CISCO-WAN-MG-MIB", "mgDnsResolutionType"),
        ("CISCO-WAN-MG-MIB", "mgDomainNameRowStatus"))
)
if mibBuilder.loadTexts:
    mediaGatewayDomainNameGroup.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayDomainNameGroup.setDescription(" This group contains domain names and information about how these domain names will be resolved.")

mediaGatewayControllerGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 9)
)
mediaGatewayControllerGroup2.setObjects(
      *(("CISCO-WAN-MG-MIB", "maxConcurrentMgcs"),
        ("CISCO-WAN-MG-MIB", "mgcName"),
        ("CISCO-WAN-MG-MIB", "mgcRowStatus"))
)
if mibBuilder.loadTexts:
    mediaGatewayControllerGroup2.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayControllerGroup2.setDescription("This group contains objects that describe the Media Gateway Controllers with which the Media gateway communicates.")

mediaGatewayEndptRepetitionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 2, 10)
)
mediaGatewayEndptRepetitionGroup.setObjects(
    ("CISCO-WAN-MG-MIB", "mgEndpointRepetition")
)
if mibBuilder.loadTexts:
    mediaGatewayEndptRepetitionGroup.setStatus("current")
if mibBuilder.loadTexts:
    mediaGatewayEndptRepetitionGroup.setDescription("This group contains repetition objects describing the media gateway's endpoints as defined in the mgEndpointExtTable.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

mgMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 1, 1)
)
mgMIBCompliance.setObjects(
      *(("CISCO-WAN-MG-MIB", "mediaGatewayGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayEndpointGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayLineGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerResolutionGroup"))
)
if mibBuilder.loadTexts:
    mgMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    mgMIBCompliance.setDescription("The compliance statement for the SNMP entities which implement MGMIB.")

mgMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 1, 2)
)
mgMIBCompliance1.setObjects(
      *(("CISCO-WAN-MG-MIB", "mediaGatewayGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerGroup1"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayEndpointGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayLineGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayDomainNameGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerResolutionGroup1"))
)
if mibBuilder.loadTexts:
    mgMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    mgMIBCompliance1.setDescription("The compliance statement for the SNMP entities which implement MGMIB.")

mgMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 1, 3)
)
mgMIBCompliance2.setObjects(
      *(("CISCO-WAN-MG-MIB", "mediaGatewayGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerGroup2"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayEndpointGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayLineGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayDomainNameGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerResolutionGroup1"))
)
if mibBuilder.loadTexts:
    mgMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    mgMIBCompliance2.setDescription("The compliance statement for the SNMP entities which implement MGMIB.")

mgMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 10, 3, 1, 4)
)
mgMIBCompliance3.setObjects(
      *(("CISCO-WAN-MG-MIB", "mediaGatewayGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerGroup2"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayEndpointGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayLineGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayDomainNameGroup"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayControllerResolutionGroup1"),
        ("CISCO-WAN-MG-MIB", "mediaGatewayEndptRepetitionGroup"))
)
if mibBuilder.loadTexts:
    mgMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mgMIBCompliance3.setDescription("The compliance statement for the SNMP entities which implement MGMIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-MG-MIB",
    **{"ciscoWanMgMIB": ciscoWanMgMIB,
       "ciscoWanMgMIBObjects": ciscoWanMgMIBObjects,
       "mediaGateway": mediaGateway,
       "mgName": mgName,
       "mgAdministrativeState": mgAdministrativeState,
       "mgAdministrativeStateControl": mgAdministrativeStateControl,
       "mgShutdownGraceTime": mgShutdownGraceTime,
       "mgSupportedProtocolTable": mgSupportedProtocolTable,
       "mgSupportedProtocolEntry": mgSupportedProtocolEntry,
       "mgProtocolNumber": mgProtocolNumber,
       "mgProtocolName": mgProtocolName,
       "mediaGatewayController": mediaGatewayController,
       "mgcTable": mgcTable,
       "mgcEntry": mgcEntry,
       "mgcNumber": mgcNumber,
       "mgcName": mgcName,
       "mgcDnsResolution": mgcDnsResolution,
       "mgcAssociationState": mgcAssociationState,
       "mgcAssociationStateControl": mgcAssociationStateControl,
       "mgcUnassociationPolicy": mgcUnassociationPolicy,
       "mgcCommLossUnassociationTimeout": mgcCommLossUnassociationTimeout,
       "mgcRowStatus": mgcRowStatus,
       "mgcProtocolTable": mgcProtocolTable,
       "mgcProtocolEntry": mgcProtocolEntry,
       "mgcProtocolRowStatus": mgcProtocolRowStatus,
       "maxConcurrentMgcs": maxConcurrentMgcs,
       "mediaGatewayEndpoint": mediaGatewayEndpoint,
       "mgEndpointTable": mgEndpointTable,
       "mgEndpointEntry": mgEndpointEntry,
       "mgEndpointNumber": mgEndpointNumber,
       "mgEndpointLineNumber": mgEndpointLineNumber,
       "mgEndpointName": mgEndpointName,
       "mgEndpointSpeed": mgEndpointSpeed,
       "mgEndpointState": mgEndpointState,
       "mgEndpointChannelMap": mgEndpointChannelMap,
       "mgEndpointRowStatus": mgEndpointRowStatus,
       "mgEndpointCreationPolicy": mgEndpointCreationPolicy,
       "mgEndpointExtTable": mgEndpointExtTable,
       "mgEndpointExtEntry": mgEndpointExtEntry,
       "mgEndpointRepetition": mgEndpointRepetition,
       "mediaGatewayLine": mediaGatewayLine,
       "lineAssignmentTable": lineAssignmentTable,
       "lineAssignmentEntry": lineAssignmentEntry,
       "lineNumber": lineNumber,
       "channelAssignment": channelAssignment,
       "lineName": lineName,
       "mediaGatewayControllerResolution": mediaGatewayControllerResolution,
       "mgcResolutionTable": mgcResolutionTable,
       "mgcResolutionEntry": mgcResolutionEntry,
       "mgcResolutionIndex": mgcResolutionIndex,
       "mgcResolutionName": mgcResolutionName,
       "mgcResolutionIpAddress": mgcResolutionIpAddress,
       "mgcResolutionCommState": mgcResolutionCommState,
       "mgcResolutionPreference": mgcResolutionPreference,
       "mgcResolutionRowStatus": mgcResolutionRowStatus,
       "mgcDnsResolutionFlag": mgcDnsResolutionFlag,
       "mediaGatewayDomainName": mediaGatewayDomainName,
       "mgDomainNameTable": mgDomainNameTable,
       "mgDomainNameEntry": mgDomainNameEntry,
       "mgDomainNameIndex": mgDomainNameIndex,
       "mgDomainName": mgDomainName,
       "mgDnsResolutionType": mgDnsResolutionType,
       "mgDomainNameRowStatus": mgDomainNameRowStatus,
       "mgMIBConformance": mgMIBConformance,
       "mgMIBCompliances": mgMIBCompliances,
       "mgMIBCompliance": mgMIBCompliance,
       "mgMIBCompliance1": mgMIBCompliance1,
       "mgMIBCompliance2": mgMIBCompliance2,
       "mgMIBCompliance3": mgMIBCompliance3,
       "mgMIBGroups": mgMIBGroups,
       "mediaGatewayGroup": mediaGatewayGroup,
       "mediaGatewayControllerGroup": mediaGatewayControllerGroup,
       "mediaGatewayEndpointGroup": mediaGatewayEndpointGroup,
       "mediaGatewayLineGroup": mediaGatewayLineGroup,
       "mediaGatewayControllerResolutionGroup": mediaGatewayControllerResolutionGroup,
       "mediaGatewayControllerGroup1": mediaGatewayControllerGroup1,
       "mediaGatewayControllerResolutionGroup1": mediaGatewayControllerResolutionGroup1,
       "mediaGatewayDomainNameGroup": mediaGatewayDomainNameGroup,
       "mediaGatewayControllerGroup2": mediaGatewayControllerGroup2,
       "mediaGatewayEndptRepetitionGroup": mediaGatewayEndptRepetitionGroup}
)
