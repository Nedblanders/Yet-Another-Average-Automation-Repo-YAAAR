# SNMP MIB module (SYSLOG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\SYSLOG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:39:30 2026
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

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp")

(SyslogFacility,
 SyslogSeverity) = mibBuilder.importSymbols(
    "SYSLOG-TC-MIB",
    "SyslogFacility",
    "SyslogSeverity")


# MODULE-IDENTITY

syslogMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 200)
)
if mibBuilder.loadTexts:
    syslogMIB.setRevisions(
        ("2007-03-04 00:00",)
    )
if mibBuilder.loadTexts:
    syslogMIB.setLastUpdated("200703040000Z")
if mibBuilder.loadTexts:
    syslogMIB.setOrganization("IETF Syslog Working Group")
if mibBuilder.loadTexts:
    syslogMIB.setContactInfo(" Glenn Mansfield Keeni Postal: Cyber Solutions Inc. 6-6-3, Minami Yoshinari Aoba-ku, Sendai, Japan 989-3204. Tel: +81-22-303-4012 Fax: +81-22-303-4015 E-mail: glenn@cysols.com Support Group E-mail: syslog@ietf.org ")
if mibBuilder.loadTexts:
    syslogMIB.setDescription("The MIB module for monitoring syslog applications. A syslog application sends and/or receives syslog messages. The reader is referred to [RFCPROT] for a description of the various roles of a syslog application viz. ''sender'', ''receiver'' and ''relay''. The discussion in this document in general applies to a generic syslog application. For special cases the specific role of the syslog application will be mentioned. Copyright (C) The IETF Trust (2008). This version of this MIB module is part of RFC XXXX; see the RFC itself for full legal notices. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class SyslogRoles(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("sender", 0),
          ("receiver", 1),
          ("relay", 2))
    )
    if mibBuilder.loadTexts:
        description = "This textual convention enumerates the roles of a syslog application. Note that a syslog application can have multiple roles. "
    if mibBuilder.loadTexts:
        reference = "The Syslog Protocol [RFCPROT] sec. 3. "


class SyslogEncapsulation(TextualConvention, Integer32):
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
        *(("other", 1),
          ("none", 2),
          ("tls", 3),
          ("beep", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention enumerates the encapsulations of the syslog message that is used between syslog application endpoints. "
    if mibBuilder.loadTexts:
        reference = "Transmission of syslog messages over UDP [RFCUDPX], TLS Transport Mapping for Syslog [RFCTLSX], Reliable Delivery for syslog [RFC3195]. "


# MIB Managed Objects in the order of their OIDs

_SyslogNotifications_ObjectIdentity = ObjectIdentity
syslogNotifications = _SyslogNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 200, 0)
)
_SyslogObjects_ObjectIdentity = ObjectIdentity
syslogObjects = _SyslogObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 200, 1)
)
_SyslogControlTable_Object = MibTable
syslogControlTable = _SyslogControlTable_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1)
)
if mibBuilder.loadTexts:
    syslogControlTable.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlTable.setDescription("A table containing the configuration parameters pertaining to the syslog applications serviced by an SNMP agent. ")
_SyslogControlEntry_Object = MibTableRow
syslogControlEntry = _SyslogControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1)
)
syslogControlEntry.setIndexNames(
    (0, "SYSLOG-MIB", "syslogControlIndex"),
)
if mibBuilder.loadTexts:
    syslogControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlEntry.setDescription("The configuration parameters pertaining to a syslog application. ")


class _SyslogControlIndex_Type(Unsigned32):
    """Custom type syslogControlIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_SyslogControlIndex_Type.__name__ = "Unsigned32"
_SyslogControlIndex_Object = MibTableColumn
syslogControlIndex = _SyslogControlIndex_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 1),
    _SyslogControlIndex_Type()
)
syslogControlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    syslogControlIndex.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlIndex.setDescription("The Index that uniquely identifies the syslog application in the syslogControlTable. The value of the index for a syslog application may not be the same across system reboots. Users and applications will need to determine the index of a syslog application after system reboots. ")
_SyslogControlDescr_Type = SnmpAdminString
_SyslogControlDescr_Object = MibTableColumn
syslogControlDescr = _SyslogControlDescr_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 2),
    _SyslogControlDescr_Type()
)
syslogControlDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlDescr.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlDescr.setDescription("A user definable description of the syslog application. This description could be used by syslog management applications e.g. in reports or in user interfaces. ")
_SyslogControlRoles_Type = SyslogRoles
_SyslogControlRoles_Object = MibTableColumn
syslogControlRoles = _SyslogControlRoles_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 3),
    _SyslogControlRoles_Type()
)
syslogControlRoles.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlRoles.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlRoles.setDescription("The roles of the syslog application. ")
_SyslogControlBindAddrType_Type = InetAddressType
_SyslogControlBindAddrType_Object = MibTableColumn
syslogControlBindAddrType = _SyslogControlBindAddrType_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 4),
    _SyslogControlBindAddrType_Type()
)
syslogControlBindAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlBindAddrType.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlBindAddrType.setDescription("The type of Internet address which follows in syslogControlBindAddr. If this syslog application is not a syslog receiver, the value of this object will be 'unknown' (0). ")
_SyslogControlBindAddr_Type = InetAddress
_SyslogControlBindAddr_Object = MibTableColumn
syslogControlBindAddr = _SyslogControlBindAddr_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 5),
    _SyslogControlBindAddr_Type()
)
syslogControlBindAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlBindAddr.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlBindAddr.setDescription("The specific address the syslog receiver will bind to. The format of the address is specified by the corresponding syslogControlBindAddrType object. If the address is specified in the DNS domain name format [syslogControlBindAddrType = 'dns'], the corresponding IPv4 or IPv6 address obtained at the time of the binding operation by the syslog application, will be used. If this syslog application is not a syslog receiver, the value of this object will be a zero-length string. ")
_SyslogControlBindPort_Type = InetPortNumber
_SyslogControlBindPort_Object = MibTableColumn
syslogControlBindPort = _SyslogControlBindPort_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 6),
    _SyslogControlBindPort_Type()
)
syslogControlBindPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlBindPort.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlBindPort.setDescription("The port number that this syslog receiver will bind to. If this syslog application is not a syslog receiver the value of this object will be zero. ")
_SyslogControlEncapsulation_Type = SyslogEncapsulation
_SyslogControlEncapsulation_Object = MibTableColumn
syslogControlEncapsulation = _SyslogControlEncapsulation_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 7),
    _SyslogControlEncapsulation_Type()
)
syslogControlEncapsulation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlEncapsulation.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlEncapsulation.setDescription("The encapsulation that will be used for syslog messages by the syslog receiver. If this syslog application is not a syslog receiver the value of this object will be ''other''. ")
_SyslogControlMaxMessageSize_Type = Unsigned32
_SyslogControlMaxMessageSize_Object = MibTableColumn
syslogControlMaxMessageSize = _SyslogControlMaxMessageSize_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 8),
    _SyslogControlMaxMessageSize_Type()
)
syslogControlMaxMessageSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlMaxMessageSize.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlMaxMessageSize.setReference("The Syslog Protocol [RFCPROT] sec. 6.1. ")
if mibBuilder.loadTexts:
    syslogControlMaxMessageSize.setDescription("The maximum size of the syslog messages in bytes for this syslog application. A syslog receiver may reject or truncate messages larger than the specified maximum syslog message size. ")


class _SyslogControlConfFileName_Type(SnmpAdminString):
    """Custom type syslogControlConfFileName based on SnmpAdminString"""
    defaultValue = OctetString("/etc/syslog.conf")


_SyslogControlConfFileName_Type.__name__ = "SnmpAdminString"
_SyslogControlConfFileName_Object = MibTableColumn
syslogControlConfFileName = _SyslogControlConfFileName_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 9),
    _SyslogControlConfFileName_Type()
)
syslogControlConfFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlConfFileName.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlConfFileName.setDescription("The fullpath name of the configuration file where the syslog application's message selection and corresponding action rules will be read from. If the syslog application does not support the specification of a configuration file, the value of this object will be a zero-length string. ")


class _SyslogControlStorageType_Type(StorageType):
    """Custom type syslogControlStorageType based on StorageType"""
    defaultValue = 3


_SyslogControlStorageType_Type.__name__ = "StorageType"
_SyslogControlStorageType_Object = MibTableColumn
syslogControlStorageType = _SyslogControlStorageType_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 11),
    _SyslogControlStorageType_Type()
)
syslogControlStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlStorageType.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlStorageType.setDescription("This object defines whether the parameters defined in this row are kept in volatile storage and lost upon reboot or are backed up by non-volatile or permanent storage. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. ")
_SyslogControlRowStatus_Type = RowStatus
_SyslogControlRowStatus_Object = MibTableColumn
syslogControlRowStatus = _SyslogControlRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 1, 1, 12),
    _SyslogControlRowStatus_Type()
)
syslogControlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogControlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlRowStatus.setDescription("This object is used to create, modify and delete rows in the syslogControlTable. The value of syslogControlDescr can be changed when this object is in state ''active'' or in ''notInService''. The other objects in a row can be modified only when the value of this object in the corresponding conceptual row is not ''active''. Thus to modify one or more of the objects in this conceptual row, a. change the row status to ''notInService'', b. change the values of the row c. change the row status to ''active'' The syslogControlRowStatus may be changed to ''active'' if all the managed objects in the conceptual row with MAX-ACCESS read-create except syslogControlBindPort and syslogControlEncapsulation have been assigned valid values. ")
_SyslogOperationsTable_Object = MibTable
syslogOperationsTable = _SyslogOperationsTable_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2)
)
if mibBuilder.loadTexts:
    syslogOperationsTable.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsTable.setDescription("A table containing operations information about the syslog applications serviced by an SNMP agent. This table complements the (configuration) information in syslogControlTable . ")
_SyslogOperationsEntry_Object = MibTableRow
syslogOperationsEntry = _SyslogOperationsEntry_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1)
)
if mibBuilder.loadTexts:
    syslogOperationsEntry.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsEntry.setDescription("The operations information pertaining to a syslog application. ")
_SyslogOperationsMsgsReceived_Type = Counter32
_SyslogOperationsMsgsReceived_Object = MibTableColumn
syslogOperationsMsgsReceived = _SyslogOperationsMsgsReceived_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 1),
    _SyslogOperationsMsgsReceived_Type()
)
syslogOperationsMsgsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsMsgsReceived.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsMsgsReceived.setDescription("The number of messages received by the syslog receiver. This includes messages that were discarded. If this syslog application is not a syslog receiver the value of this object will be zero. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogOperationsCounterDiscontinuityTime. ")
_SyslogOperationsMsgsTransmitted_Type = Counter32
_SyslogOperationsMsgsTransmitted_Object = MibTableColumn
syslogOperationsMsgsTransmitted = _SyslogOperationsMsgsTransmitted_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 2),
    _SyslogOperationsMsgsTransmitted_Type()
)
syslogOperationsMsgsTransmitted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsMsgsTransmitted.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsMsgsTransmitted.setDescription("The number of messages transmitted by the syslog sender. This does not include the messages that could not be queued for transmission by the syslog sender. If this syslog application is not a syslog sender the value of this object will be zero. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogOperationsCounterDiscontinuityTime. ")
_SyslogOperationsMsgsRelayed_Type = Counter32
_SyslogOperationsMsgsRelayed_Object = MibTableColumn
syslogOperationsMsgsRelayed = _SyslogOperationsMsgsRelayed_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 3),
    _SyslogOperationsMsgsRelayed_Type()
)
syslogOperationsMsgsRelayed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsMsgsRelayed.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsMsgsRelayed.setReference("The Syslog Protocol [RFCPROT] sec. 3. ")
if mibBuilder.loadTexts:
    syslogOperationsMsgsRelayed.setDescription("The number of messages relayed by the syslog relay to other syslog applications. If this syslog application is not a syslog relay the value of this object will be zero. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogOperationsCounterDiscontinuityTime. ")
_SyslogOperationsMsgsDropped_Type = Counter32
_SyslogOperationsMsgsDropped_Object = MibTableColumn
syslogOperationsMsgsDropped = _SyslogOperationsMsgsDropped_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 4),
    _SyslogOperationsMsgsDropped_Type()
)
syslogOperationsMsgsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsMsgsDropped.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsMsgsDropped.setDescription("The number of messages that could not be queued for transmission by the syslog sender. If this syslog application is not a syslog sender the value of this object will be zero. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogOperationsCounterDiscontinuityTime. ")
_SyslogOperationsMsgsMalFormed_Type = Counter32
_SyslogOperationsMsgsMalFormed_Object = MibTableColumn
syslogOperationsMsgsMalFormed = _SyslogOperationsMsgsMalFormed_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 5),
    _SyslogOperationsMsgsMalFormed_Type()
)
syslogOperationsMsgsMalFormed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsMsgsMalFormed.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsMsgsMalFormed.setReference("The Syslog Protocol [RFCPROT] sec. 6.3. ")
if mibBuilder.loadTexts:
    syslogOperationsMsgsMalFormed.setDescription("The number of messages received by the syslog receiver which had malformed header. If this syslog application is not a syslog receiver, then this object will have a zero value. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogOperationsCounterDiscontinuityTime. ")
_SyslogOperationsMsgsDiscarded_Type = Counter32
_SyslogOperationsMsgsDiscarded_Object = MibTableColumn
syslogOperationsMsgsDiscarded = _SyslogOperationsMsgsDiscarded_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 6),
    _SyslogOperationsMsgsDiscarded_Type()
)
syslogOperationsMsgsDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsMsgsDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsMsgsDiscarded.setReference("The Syslog Protocol [RFCPROT] sec. 6.1. ")
if mibBuilder.loadTexts:
    syslogOperationsMsgsDiscarded.setDescription("The number of messages that were discarded by the syslog receiver. This will include messages that were discarded because the message size was greater than the system's maximum message size. If this syslog application is not a syslog receiver this object will have a zero value. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogOperationsCounterDiscontinuityTime. ")
_SyslogOperationsLastMsgRecdTime_Type = TimeStamp
_SyslogOperationsLastMsgRecdTime_Object = MibTableColumn
syslogOperationsLastMsgRecdTime = _SyslogOperationsLastMsgRecdTime_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 7),
    _SyslogOperationsLastMsgRecdTime_Type()
)
syslogOperationsLastMsgRecdTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsLastMsgRecdTime.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsLastMsgRecdTime.setDescription("The value of sysUpTime when the last message was received by the syslog receiver. If this syslog application is not a syslog receiver or, if no messages have been received by this syslog application, since the last re-initialization of the local SNMP management subsystem, then this object will have a zero value. ")
_SyslogOperationsLastMsgTransmittedTime_Type = TimeStamp
_SyslogOperationsLastMsgTransmittedTime_Object = MibTableColumn
syslogOperationsLastMsgTransmittedTime = _SyslogOperationsLastMsgTransmittedTime_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 8),
    _SyslogOperationsLastMsgTransmittedTime_Type()
)
syslogOperationsLastMsgTransmittedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsLastMsgTransmittedTime.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsLastMsgTransmittedTime.setDescription("The value of sysUpTime when the last message was transmitted by the syslog sender. If this syslog application is not a syslog sender or, if no messages have been transmitted by this syslog application, since the last re-initialization of the local management subsystem, then this object will have a zero value. ")
_SyslogOperationsStartTime_Type = TimeStamp
_SyslogOperationsStartTime_Object = MibTableColumn
syslogOperationsStartTime = _SyslogOperationsStartTime_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 9),
    _SyslogOperationsStartTime_Type()
)
syslogOperationsStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsStartTime.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsStartTime.setDescription("The value of sysUpTime when this syslog application was started. ")
_SyslogOperationsLastError_Type = SnmpAdminString
_SyslogOperationsLastError_Object = MibTableColumn
syslogOperationsLastError = _SyslogOperationsLastError_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 10),
    _SyslogOperationsLastError_Type()
)
syslogOperationsLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsLastError.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsLastError.setDescription("A description of the last error related to sending, receiving or processing a syslog message that was encountered by this syslog application. If no error has been encountered by this syslog application then the value of this object will be a zero-length string. If no error has been encountered by this syslog application since the last re-initialization of the local management subsystem then the value of this object will be a zero-length string. ")
_SyslogOperationsLastErrorTime_Type = TimeStamp
_SyslogOperationsLastErrorTime_Object = MibTableColumn
syslogOperationsLastErrorTime = _SyslogOperationsLastErrorTime_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 11),
    _SyslogOperationsLastErrorTime_Type()
)
syslogOperationsLastErrorTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsLastErrorTime.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsLastErrorTime.setDescription("The value of sysUpTime when the last error was encountered. If no error has been encountered by this syslog application since the last re-initialization of the local management subsystem, then this object will have a zero value. ")


class _SyslogOperationsRunIndex_Type(Integer32):
    """Custom type syslogOperationsRunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_SyslogOperationsRunIndex_Type.__name__ = "Integer32"
_SyslogOperationsRunIndex_Object = MibTableColumn
syslogOperationsRunIndex = _SyslogOperationsRunIndex_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 12),
    _SyslogOperationsRunIndex_Type()
)
syslogOperationsRunIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsRunIndex.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsRunIndex.setDescription("If the Host resource MIB is instantiated on the host then this entry will have the value of the hrSWRunIndex of the corresponding entry in the hrSWRunTable. Note that the hrSWRunIndex is not persistent across system reboots or software restarts. The value of syslogOperationsRunIndex SHOULD reference the latest value of the hrSWRunIndex of the corresponding entry in the hrSWRunTable. The special value of zero indicates that the Host resource MIB is not instantiated. ")
_SyslogOperationsCounterDiscontinuityTime_Type = TimeStamp
_SyslogOperationsCounterDiscontinuityTime_Object = MibTableColumn
syslogOperationsCounterDiscontinuityTime = _SyslogOperationsCounterDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 13),
    _SyslogOperationsCounterDiscontinuityTime_Type()
)
syslogOperationsCounterDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsCounterDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsCounterDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this syslog application's counters, viz., counters with OID prefix 'syslogOperationsMsgsReceived' or 'syslogOperationsMsgsTransmitted' or 'syslogOperationsMsgsRelayed' or 'syslogOperationsMsgsDropped' or 'syslogOperationsMsgsMalFormed' or 'syslogOperationsMsgsDiscarded' suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object will have a zero value. ")


class _SyslogOperationsStatus_Type(Integer32):
    """Custom type syslogOperationsStatus based on Integer32"""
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
        *(("unknown", 1),
          ("started", 2),
          ("suspended", 3),
          ("stopped", 4))
    )


_SyslogOperationsStatus_Type.__name__ = "Integer32"
_SyslogOperationsStatus_Object = MibTableColumn
syslogOperationsStatus = _SyslogOperationsStatus_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 2, 1, 14),
    _SyslogOperationsStatus_Type()
)
syslogOperationsStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogOperationsStatus.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsStatus.setDescription("The status of the syslog application. ")
_SyslogPriorityTable_Object = MibTable
syslogPriorityTable = _SyslogPriorityTable_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3)
)
if mibBuilder.loadTexts:
    syslogPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityTable.setDescription("A table containing the relay configuration parameters pertaining to the syslog applications serviced by an SNMP agent. ")
_SyslogPriorityEntry_Object = MibTableRow
syslogPriorityEntry = _SyslogPriorityEntry_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1)
)
syslogPriorityEntry.setIndexNames(
    (0, "SYSLOG-MIB", "syslogControlIndex"),
    (0, "SYSLOG-MIB", "syslogPriorityFacility"),
    (0, "SYSLOG-MIB", "syslogPrioritySeverity"),
)
if mibBuilder.loadTexts:
    syslogPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityEntry.setDescription("The relay configuration parameters pertaining to a syslog application. ")
_SyslogPriorityFacility_Type = SyslogFacility
_SyslogPriorityFacility_Object = MibTableColumn
syslogPriorityFacility = _SyslogPriorityFacility_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1, 1),
    _SyslogPriorityFacility_Type()
)
syslogPriorityFacility.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    syslogPriorityFacility.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityFacility.setDescription("The facility value of this entry. ")
_SyslogPrioritySeverity_Type = SyslogSeverity
_SyslogPrioritySeverity_Object = MibTableColumn
syslogPrioritySeverity = _SyslogPrioritySeverity_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1, 2),
    _SyslogPrioritySeverity_Type()
)
syslogPrioritySeverity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    syslogPrioritySeverity.setStatus("current")
if mibBuilder.loadTexts:
    syslogPrioritySeverity.setDescription("The severity value of this entry. ")
_SyslogPriorityDescr_Type = SnmpAdminString
_SyslogPriorityDescr_Object = MibTableColumn
syslogPriorityDescr = _SyslogPriorityDescr_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1, 3),
    _SyslogPriorityDescr_Type()
)
syslogPriorityDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogPriorityDescr.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityDescr.setDescription("A textual description of this priority entry. ")
_SyslogPriorityDestinationIndex_Type = Unsigned32
_SyslogPriorityDestinationIndex_Object = MibTableColumn
syslogPriorityDestinationIndex = _SyslogPriorityDestinationIndex_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1, 4),
    _SyslogPriorityDestinationIndex_Type()
)
syslogPriorityDestinationIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogPriorityDestinationIndex.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityDestinationIndex.setDescription("On systems where the priority value in a syslog message indicates the destination to which a syslog message should be relayed, the value of this object will identify the row in syslogRelayTable that contains information about the relay destination to which messages which have the priority value represented by syslogPriorityFacility and syslogPrioritySeverity values of this row will be relayed. A value of 0 will indicate that there is no corresponding row in the syslogRelayTable table. ")


class _SyslogPriorityStorageType_Type(StorageType):
    """Custom type syslogPriorityStorageType based on StorageType"""
    defaultValue = 3


_SyslogPriorityStorageType_Type.__name__ = "StorageType"
_SyslogPriorityStorageType_Object = MibTableColumn
syslogPriorityStorageType = _SyslogPriorityStorageType_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1, 5),
    _SyslogPriorityStorageType_Type()
)
syslogPriorityStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogPriorityStorageType.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityStorageType.setDescription("This object defines whether the parameters defined in this row are kept in volatile storage and lost upon reboot or are backed up by non-volatile or permanent storage. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. ")
_SyslogPriorityRowStatus_Type = RowStatus
_SyslogPriorityRowStatus_Object = MibTableColumn
syslogPriorityRowStatus = _SyslogPriorityRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 3, 1, 6),
    _SyslogPriorityRowStatus_Type()
)
syslogPriorityRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogPriorityRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityRowStatus.setDescription("This object is used to create, modify and delete rows in the syslogPriorityTable. The value of syslogPriorityDescr can be changed when this object is in state ''active'' or in ''notInService''. The other objects in a row can be modified only when the value of this object in the corresponding conceptual row is not ''active''. Thus to modify one or more of the objects in this conceptual row, a. change the row status to ''notInService'', b. change the values of the row c. change the row status to ''active'' The syslogPriorityRowStatus may be changed to ''active'' if all the managed objects in the conceptual row with MAX-ACCESS read-create have been assigned valid values. ")
_SyslogRelayTable_Object = MibTable
syslogRelayTable = _SyslogRelayTable_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4)
)
if mibBuilder.loadTexts:
    syslogRelayTable.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayTable.setDescription("A table containing information for the relay destinations. ")
_SyslogRelayEntry_Object = MibTableRow
syslogRelayEntry = _SyslogRelayEntry_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1)
)
syslogRelayEntry.setIndexNames(
    (0, "SYSLOG-MIB", "syslogRelayIndex"),
)
if mibBuilder.loadTexts:
    syslogRelayEntry.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayEntry.setDescription("The information pertaining to a syslog message relay destination. ")


class _SyslogRelayIndex_Type(Unsigned32):
    """Custom type syslogRelayIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_SyslogRelayIndex_Type.__name__ = "Unsigned32"
_SyslogRelayIndex_Object = MibTableColumn
syslogRelayIndex = _SyslogRelayIndex_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 1),
    _SyslogRelayIndex_Type()
)
syslogRelayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    syslogRelayIndex.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayIndex.setDescription("The Index that uniquely identifies the syslog relay in the syslogRelayTable. The value of the index for a syslog relay may not be the same across system reboots. Users and applications will need to determine the index of a syslog relay after system reboots. ")
_SyslogRelayDescr_Type = SnmpAdminString
_SyslogRelayDescr_Object = MibTableColumn
syslogRelayDescr = _SyslogRelayDescr_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 2),
    _SyslogRelayDescr_Type()
)
syslogRelayDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayDescr.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayDescr.setDescription("A user definable description of the syslog relay. This description could be used by syslog management applications e.g. in reports or in user interfaces. ")
_SyslogRelayAddrType_Type = InetAddressType
_SyslogRelayAddrType_Object = MibTableColumn
syslogRelayAddrType = _SyslogRelayAddrType_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 3),
    _SyslogRelayAddrType_Type()
)
syslogRelayAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayAddrType.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayAddrType.setDescription("The type of Internet address which follows in syslogRelayAddr. ")
_SyslogRelayAddr_Type = InetAddress
_SyslogRelayAddr_Object = MibTableColumn
syslogRelayAddr = _SyslogRelayAddr_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 4),
    _SyslogRelayAddr_Type()
)
syslogRelayAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayAddr.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayAddr.setDescription("The address of the syslog relay . The format of the address is specified by the corresponding syslogRelayAddrType object. If the address is specified in the DNS domain name format [syslogRelayAddrType = 'dns'], the corresponding IPv4 or IPv6 address obtained at the time of the relay operation by the syslog application, will be used. ")
_SyslogRelayPort_Type = InetPortNumber
_SyslogRelayPort_Object = MibTableColumn
syslogRelayPort = _SyslogRelayPort_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 5),
    _SyslogRelayPort_Type()
)
syslogRelayPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayPort.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayPort.setDescription("The port number of the syslog relay. ")
_SyslogRelayEncapsulation_Type = SyslogEncapsulation
_SyslogRelayEncapsulation_Object = MibTableColumn
syslogRelayEncapsulation = _SyslogRelayEncapsulation_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 6),
    _SyslogRelayEncapsulation_Type()
)
syslogRelayEncapsulation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayEncapsulation.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayEncapsulation.setDescription("The encapsulation that will be used for syslog messages sent by the syslog sender to the relay destination. ")
_SyslogRelayMsgsRelayed_Type = Counter32
_SyslogRelayMsgsRelayed_Object = MibTableColumn
syslogRelayMsgsRelayed = _SyslogRelayMsgsRelayed_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 7),
    _SyslogRelayMsgsRelayed_Type()
)
syslogRelayMsgsRelayed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogRelayMsgsRelayed.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayMsgsRelayed.setReference("The Syslog Protocol [RFCPROT] sec. 3. ")
if mibBuilder.loadTexts:
    syslogRelayMsgsRelayed.setDescription("The number of messages relayed by the syslog relay to this relay destination. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of syslogRelayCounterDiscontinuityTime. ")
_SyslogRelayCounterDiscontinuityTime_Type = TimeStamp
_SyslogRelayCounterDiscontinuityTime_Object = MibTableColumn
syslogRelayCounterDiscontinuityTime = _SyslogRelayCounterDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 8),
    _SyslogRelayCounterDiscontinuityTime_Type()
)
syslogRelayCounterDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    syslogRelayCounterDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayCounterDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which counters with OID prefix 'syslogRelayMsgsRelayed' suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object will have a zero value. ")


class _SyslogRelayStorageType_Type(StorageType):
    """Custom type syslogRelayStorageType based on StorageType"""
    defaultValue = 3


_SyslogRelayStorageType_Type.__name__ = "StorageType"
_SyslogRelayStorageType_Object = MibTableColumn
syslogRelayStorageType = _SyslogRelayStorageType_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 9),
    _SyslogRelayStorageType_Type()
)
syslogRelayStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayStorageType.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayStorageType.setDescription("This object defines whether the parameters defined in this row are kept in volatile storage and lost upon reboot or are backed up by non-volatile or permanent storage. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. ")
_SyslogRelayRowStatus_Type = RowStatus
_SyslogRelayRowStatus_Object = MibTableColumn
syslogRelayRowStatus = _SyslogRelayRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 200, 1, 4, 1, 10),
    _SyslogRelayRowStatus_Type()
)
syslogRelayRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    syslogRelayRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayRowStatus.setDescription("This object is used to create, modify and delete rows in the syslogRelayTable. The value of syslogRelayDescr can be changed when this object is in state ''active'' or in ''notInService''. The other objects in a row can be modified only when the value of this object in the corresponding conceptual row is not ''active''. Thus to modify one or more of the objects in this conceptual row, a. change the row status to ''notInService'', b. change the values of the row c. change the row status to ''active'' The syslogRelayRowStatus may be changed to ''active'' if all the managed objects in the conceptual row with MAX-ACCESS read-create have been assigned valid values. ")
_SyslogConformance_ObjectIdentity = ObjectIdentity
syslogConformance = _SyslogConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 200, 3)
)
_SyslogGroups_ObjectIdentity = ObjectIdentity
syslogGroups = _SyslogGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 200, 3, 1)
)
_SyslogCompliances_ObjectIdentity = ObjectIdentity
syslogCompliances = _SyslogCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 200, 3, 2)
)
syslogControlEntry.registerAugmentions(
    ("SYSLOG-MIB",
     "syslogOperationsEntry")
)
syslogOperationsEntry.setIndexNames(*syslogControlEntry.getIndexNames())

# Managed Objects groups

syslogOperationsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 200, 3, 1, 1)
)
syslogOperationsGroup.setObjects(
      *(("SYSLOG-MIB", "syslogOperationsMsgsReceived"),
        ("SYSLOG-MIB", "syslogOperationsMsgsTransmitted"),
        ("SYSLOG-MIB", "syslogOperationsMsgsRelayed"),
        ("SYSLOG-MIB", "syslogOperationsMsgsDropped"),
        ("SYSLOG-MIB", "syslogOperationsMsgsMalFormed"),
        ("SYSLOG-MIB", "syslogOperationsMsgsDiscarded"),
        ("SYSLOG-MIB", "syslogOperationsLastMsgRecdTime"),
        ("SYSLOG-MIB", "syslogOperationsLastMsgTransmittedTime"),
        ("SYSLOG-MIB", "syslogOperationsStartTime"),
        ("SYSLOG-MIB", "syslogOperationsLastError"),
        ("SYSLOG-MIB", "syslogOperationsLastErrorTime"),
        ("SYSLOG-MIB", "syslogOperationsRunIndex"),
        ("SYSLOG-MIB", "syslogOperationsCounterDiscontinuityTime"),
        ("SYSLOG-MIB", "syslogOperationsStatus"))
)
if mibBuilder.loadTexts:
    syslogOperationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    syslogOperationsGroup.setDescription("A collection of objects providing message related statistics.")

syslogControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 200, 3, 1, 2)
)
syslogControlGroup.setObjects(
      *(("SYSLOG-MIB", "syslogControlDescr"),
        ("SYSLOG-MIB", "syslogControlRoles"),
        ("SYSLOG-MIB", "syslogControlBindAddrType"),
        ("SYSLOG-MIB", "syslogControlBindAddr"),
        ("SYSLOG-MIB", "syslogControlEncapsulation"),
        ("SYSLOG-MIB", "syslogControlBindPort"),
        ("SYSLOG-MIB", "syslogControlMaxMessageSize"),
        ("SYSLOG-MIB", "syslogControlConfFileName"),
        ("SYSLOG-MIB", "syslogControlStorageType"),
        ("SYSLOG-MIB", "syslogControlRowStatus"))
)
if mibBuilder.loadTexts:
    syslogControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    syslogControlGroup.setDescription("A collection of objects representing the run time parameters for the syslog applications. ")

syslogPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 200, 3, 1, 3)
)
syslogPriorityGroup.setObjects(
      *(("SYSLOG-MIB", "syslogPriorityDescr"),
        ("SYSLOG-MIB", "syslogPriorityDestinationIndex"),
        ("SYSLOG-MIB", "syslogPriorityStorageType"),
        ("SYSLOG-MIB", "syslogPriorityRowStatus"))
)
if mibBuilder.loadTexts:
    syslogPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    syslogPriorityGroup.setDescription("A collection of objects representing the priority groupings of syslog messages. ")

syslogRelayGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 200, 3, 1, 4)
)
syslogRelayGroup.setObjects(
      *(("SYSLOG-MIB", "syslogRelayDescr"),
        ("SYSLOG-MIB", "syslogRelayAddrType"),
        ("SYSLOG-MIB", "syslogRelayAddr"),
        ("SYSLOG-MIB", "syslogRelayPort"),
        ("SYSLOG-MIB", "syslogRelayEncapsulation"),
        ("SYSLOG-MIB", "syslogRelayMsgsRelayed"),
        ("SYSLOG-MIB", "syslogRelayCounterDiscontinuityTime"),
        ("SYSLOG-MIB", "syslogRelayStorageType"),
        ("SYSLOG-MIB", "syslogRelayRowStatus"))
)
if mibBuilder.loadTexts:
    syslogRelayGroup.setStatus("current")
if mibBuilder.loadTexts:
    syslogRelayGroup.setDescription("A collection of objects representing the relay destinations for syslog messages. ")


# Notification objects

syslogStatusChanged = NotificationType(
    (1, 3, 6, 1, 2, 1, 200, 0, 1)
)
syslogStatusChanged.setObjects(
      *(("SYSLOG-MIB", "syslogControlDescr"),
        ("SYSLOG-MIB", "syslogControlRoles"),
        ("SYSLOG-MIB", "syslogControlBindAddrType"),
        ("SYSLOG-MIB", "syslogControlBindAddr"),
        ("SYSLOG-MIB", "syslogControlBindPort"),
        ("SYSLOG-MIB", "syslogControlEncapsulation"),
        ("SYSLOG-MIB", "syslogControlConfFileName"),
        ("SYSLOG-MIB", "syslogOperationsStatus"))
)
if mibBuilder.loadTexts:
    syslogStatusChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogStatusChanged.setDescription("This notification is sent when a syslog application changes state. For example when the syslog application starts [syslogOperationsStatus is ''started'' ] or the syslog application stops [syslogOperationsStatus is ''suspended'' or ''stopped'']. The value of syslogOperationsStatus will be the new status of the syslog application after the change. The syslog application corresponding to the notification will be identified by the syslogOperationsIndex instance identifier of the objects in the notification. ")


# Notifications groups

syslogNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 200, 3, 1, 5)
)
syslogNotificationGroup.setObjects(
    ("SYSLOG-MIB", "syslogStatusChanged")
)
if mibBuilder.loadTexts:
    syslogNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogNotificationGroup.setDescription("A collection of notifications about the operational state of a syslog application. ")


# Agent capabilities


# Module compliance

syslogFullCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 1)
)
syslogFullCompliance1.setObjects(
      *(("SYSLOG-MIB", "syslogNotificationGroup"),
        ("SYSLOG-MIB", "syslogOperationsGroup"),
        ("SYSLOG-MIB", "syslogControlGroup"),
        ("SYSLOG-MIB", "syslogPriorityGroup"),
        ("SYSLOG-MIB", "syslogRelayGroup"))
)
if mibBuilder.loadTexts:
    syslogFullCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogFullCompliance1.setDescription("The compliance statement for SNMP entities which implement the SYSLOG-MIB with support for writable objects and notifications. Such an implementation can be both monitored and configured via SNMP. It can also send notifications about change in the operational status of the syslog application. ")

syslogFullCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 2)
)
syslogFullCompliance2.setObjects(
      *(("SYSLOG-MIB", "syslogOperationsGroup"),
        ("SYSLOG-MIB", "syslogControlGroup"),
        ("SYSLOG-MIB", "syslogPriorityGroup"),
        ("SYSLOG-MIB", "syslogRelayGroup"))
)
if mibBuilder.loadTexts:
    syslogFullCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogFullCompliance2.setDescription("The compliance statement for SNMP entities which implement the SYSLOG-MIB with support for writable objects. Such an implementation can be both monitored and configured via SNMP. ")

syslogFullCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 3)
)
syslogFullCompliance3.setObjects(
      *(("SYSLOG-MIB", "syslogOperationsGroup"),
        ("SYSLOG-MIB", "syslogControlGroup"))
)
if mibBuilder.loadTexts:
    syslogFullCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogFullCompliance3.setDescription("The compliance statement for SNMP entities which implement the SYSLOG-MIB with support for writable objects but without support for the objects in syslogPriorityGroup and syslogRelayGroup. Such an implementation can be both monitored and configured via SNMP. ")

syslogReadOnlyCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 4)
)
syslogReadOnlyCompliance1.setObjects(
      *(("SYSLOG-MIB", "syslogNotificationGroup"),
        ("SYSLOG-MIB", "syslogOperationsGroup"),
        ("SYSLOG-MIB", "syslogControlGroup"),
        ("SYSLOG-MIB", "syslogPriorityGroup"),
        ("SYSLOG-MIB", "syslogRelayGroup"))
)
if mibBuilder.loadTexts:
    syslogReadOnlyCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogReadOnlyCompliance1.setDescription("The compliance statement for SNMP entities which implement the syslog MIB without support for read-write (i.e. in read-only mode). It can also send notifications about change in the operational status of the syslog application. ")

syslogReadOnlyCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 5)
)
syslogReadOnlyCompliance2.setObjects(
      *(("SYSLOG-MIB", "syslogOperationsGroup"),
        ("SYSLOG-MIB", "syslogControlGroup"),
        ("SYSLOG-MIB", "syslogPriorityGroup"),
        ("SYSLOG-MIB", "syslogRelayGroup"))
)
if mibBuilder.loadTexts:
    syslogReadOnlyCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogReadOnlyCompliance2.setDescription("The compliance statement for SNMP entities which implement the syslog MIB without support for read-write (i.e. in read-only mode). ")

syslogReadOnlyCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 6)
)
syslogReadOnlyCompliance3.setObjects(
      *(("SYSLOG-MIB", "syslogOperationsGroup"),
        ("SYSLOG-MIB", "syslogControlGroup"))
)
if mibBuilder.loadTexts:
    syslogReadOnlyCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogReadOnlyCompliance3.setDescription("The compliance statement for SNMP entities which implement the syslog MIB without support for read-write (i.e. in read-only mode) and without support for the objects in syslogRelayGroup and syslogPriorityGroup. ")

syslogNotificationCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 200, 3, 2, 7)
)
syslogNotificationCompliance.setObjects(
    ("SYSLOG-MIB", "syslogNotificationGroup")
)
if mibBuilder.loadTexts:
    syslogNotificationCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    syslogNotificationCompliance.setDescription("The compliance statement for SNMP entities which implement the SYSLOG-MIB and support only notifications about change in the operational status of a syslog application. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "SYSLOG-MIB",
    **{"SyslogRoles": SyslogRoles,
       "SyslogEncapsulation": SyslogEncapsulation,
       "syslogMIB": syslogMIB,
       "syslogNotifications": syslogNotifications,
       "syslogStatusChanged": syslogStatusChanged,
       "syslogObjects": syslogObjects,
       "syslogControlTable": syslogControlTable,
       "syslogControlEntry": syslogControlEntry,
       "syslogControlIndex": syslogControlIndex,
       "syslogControlDescr": syslogControlDescr,
       "syslogControlRoles": syslogControlRoles,
       "syslogControlBindAddrType": syslogControlBindAddrType,
       "syslogControlBindAddr": syslogControlBindAddr,
       "syslogControlBindPort": syslogControlBindPort,
       "syslogControlEncapsulation": syslogControlEncapsulation,
       "syslogControlMaxMessageSize": syslogControlMaxMessageSize,
       "syslogControlConfFileName": syslogControlConfFileName,
       "syslogControlStorageType": syslogControlStorageType,
       "syslogControlRowStatus": syslogControlRowStatus,
       "syslogOperationsTable": syslogOperationsTable,
       "syslogOperationsEntry": syslogOperationsEntry,
       "syslogOperationsMsgsReceived": syslogOperationsMsgsReceived,
       "syslogOperationsMsgsTransmitted": syslogOperationsMsgsTransmitted,
       "syslogOperationsMsgsRelayed": syslogOperationsMsgsRelayed,
       "syslogOperationsMsgsDropped": syslogOperationsMsgsDropped,
       "syslogOperationsMsgsMalFormed": syslogOperationsMsgsMalFormed,
       "syslogOperationsMsgsDiscarded": syslogOperationsMsgsDiscarded,
       "syslogOperationsLastMsgRecdTime": syslogOperationsLastMsgRecdTime,
       "syslogOperationsLastMsgTransmittedTime": syslogOperationsLastMsgTransmittedTime,
       "syslogOperationsStartTime": syslogOperationsStartTime,
       "syslogOperationsLastError": syslogOperationsLastError,
       "syslogOperationsLastErrorTime": syslogOperationsLastErrorTime,
       "syslogOperationsRunIndex": syslogOperationsRunIndex,
       "syslogOperationsCounterDiscontinuityTime": syslogOperationsCounterDiscontinuityTime,
       "syslogOperationsStatus": syslogOperationsStatus,
       "syslogPriorityTable": syslogPriorityTable,
       "syslogPriorityEntry": syslogPriorityEntry,
       "syslogPriorityFacility": syslogPriorityFacility,
       "syslogPrioritySeverity": syslogPrioritySeverity,
       "syslogPriorityDescr": syslogPriorityDescr,
       "syslogPriorityDestinationIndex": syslogPriorityDestinationIndex,
       "syslogPriorityStorageType": syslogPriorityStorageType,
       "syslogPriorityRowStatus": syslogPriorityRowStatus,
       "syslogRelayTable": syslogRelayTable,
       "syslogRelayEntry": syslogRelayEntry,
       "syslogRelayIndex": syslogRelayIndex,
       "syslogRelayDescr": syslogRelayDescr,
       "syslogRelayAddrType": syslogRelayAddrType,
       "syslogRelayAddr": syslogRelayAddr,
       "syslogRelayPort": syslogRelayPort,
       "syslogRelayEncapsulation": syslogRelayEncapsulation,
       "syslogRelayMsgsRelayed": syslogRelayMsgsRelayed,
       "syslogRelayCounterDiscontinuityTime": syslogRelayCounterDiscontinuityTime,
       "syslogRelayStorageType": syslogRelayStorageType,
       "syslogRelayRowStatus": syslogRelayRowStatus,
       "syslogConformance": syslogConformance,
       "syslogGroups": syslogGroups,
       "syslogOperationsGroup": syslogOperationsGroup,
       "syslogControlGroup": syslogControlGroup,
       "syslogPriorityGroup": syslogPriorityGroup,
       "syslogRelayGroup": syslogRelayGroup,
       "syslogNotificationGroup": syslogNotificationGroup,
       "syslogCompliances": syslogCompliances,
       "syslogFullCompliance1": syslogFullCompliance1,
       "syslogFullCompliance2": syslogFullCompliance2,
       "syslogFullCompliance3": syslogFullCompliance3,
       "syslogReadOnlyCompliance1": syslogReadOnlyCompliance1,
       "syslogReadOnlyCompliance2": syslogReadOnlyCompliance2,
       "syslogReadOnlyCompliance3": syslogReadOnlyCompliance3,
       "syslogNotificationCompliance": syslogNotificationCompliance}
)
